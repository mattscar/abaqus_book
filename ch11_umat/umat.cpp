#include <omi_for_c.h>
#include <cmath>

// The function for the user subroutine
extern "C" void FOR_NAME(umat,UMAT) (
  double* stress, double* statev, double* ddsdde, double* sse,
  double* spd, double* scd, double* rpl, double* ddsddt,
  double* drplde, double* drpldt, double* stran, double* dstran,
  double* time, double* dtime, double* temp, double* dtemp,
  double* predef, double* dpred, char* cmname, int* ndi,
  int* nshr, int* ntens, int* nstatv, double* props,
  int* nprops, double* coords, double* drot, double* pnewdt,
  double* celent, double* dfgrd0, double* dfgrd1, int* noel,
  int* npt, int* layer, int* kspt, int* jstep, int* kinc,
  const Length cmname_len) {

  // Read parameters
  double E1 = props[0];
  double E2 = props[1];
  double eta = props[2];
  double nu = props[3];

  // Compute volumetric strain increment
  double dvol = dstran[0] + dstran[1] + dstran[2];

  // Compute shear modulus and first Lame constant in Branch 1
  double G1 = E1/(2 * (1 + nu));
  double L1 = nu * E1/((1 + nu)*(1 - 2 * nu));

  // Changes to normal stress in Branch 1
  double dsigma1[6];
  for (int i=0; i<3; i++) {
    dsigma1[i] = L1 * dvol + 2 * G1 * dstran[i];
  }

  // Changes to shear stress in Branch 1
  for (int i=3; i<6; i++) {
    dsigma1[i] = G1 * dstran[i];
  }

  // Compute shear modulus and first Lame constant in Branch 2
  double G2 = E2/(2 * (1 + nu));
  double L2 = nu * E2/((1 + nu)*(1 - 2 * nu));

  // Changes to elastic normal stress in Branch 2
  double dsigma2_elastic[6];
  for (int i=0; i<3; i++) {
    dsigma2_elastic[i] = L2 * dvol + 2 * G2 * dstran[i];
  }

  // Changes to elastic shear stress in Branch 2
  for (int i=3; i<6; i++) {
    dsigma2_elastic[i] = G2 * dstran[i];
  }

  // Compute decay and integration factors
  double dt = dtime[0];
  double tau = eta/E2;  
  double alpha, H;  
  if (dt <= 0.0) {
    alpha = 1.0;
    H = 1.0;
  } else {
    alpha = std::exp(-dt/tau);
    H = (tau/dt) * (1.0 - alpha);
  }

  // Update statev and compute changes to stress in Branch 2
  double tmp, dsigma2[6];
  for (int i=0; i<6; i++) {
    tmp = statev[i];
    statev[i] = statev[i] * alpha + H * dsigma2_elastic[i];
    dsigma2[i] = statev[i] - tmp;
  }
  
  // Update total stress
  for (int i=0; i<6; i++) {
    stress[i] += dsigma1[i] + dsigma2[i];
  }

  // Compute effective elastic modulus, shear modulus, and Lame constant
  double Eeff = E1 + E2 * H;
  double Geff = Eeff/(2 * (1 + nu));
  double Leff = nu * Eeff/((1 + nu)*(1 - 2 * nu));

  // Set values of material Jacobian
  double (*C)[6] = reinterpret_cast<double (*)[6]>(ddsdde);
  for(int i=0; i<6; i++) {
    for(int j=0; j<6; j++) {
      C[i][j] = 0.0;
    }
  }
  C[0][0] = Leff + 2 * Geff;
  C[0][1] = Leff;
  C[0][2] = Leff;
  C[1][0] = Leff;
  C[1][1] = Leff + 2 * Geff;
  C[1][2] = Leff;
  C[2][0] = Leff;
  C[2][1] = Leff;
  C[2][2] = Leff + 2 * Geff;
  C[3][3] = Geff;
  C[4][4] = Geff;
  C[5][5] = Geff;
}
