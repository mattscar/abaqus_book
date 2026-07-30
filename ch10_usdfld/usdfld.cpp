#include <omi_for_c.h>
#include <algorithm>
#include <cmath>

// The function to access data during the simulation
extern "C" void FOR_NAME(getvrm,GETVRM)(const char* var,
  double* array, int* jarray, char* flgray, int* jrcd,
  int* jmac, int* jmatyp, int* matlayo, int* laccfla,
  const Length var_len, const Length flgray_len);

// The function for the user subroutine
extern "C" void FOR_NAME(usdfld,USDFLD) (
  double* field, double* statev, double* pnewdt, double* direct,
  double* t, double* celent, double* time, double* dtime,
  char* cmname, char* orname, int* nfield, int* nstatv,
  int* noel, int* npt, int* layer, int* kspt, int* kstep,
  int* kinc, int* ndi, int* nshr, double* coords, int* jmac,
  int* jmatyp, int* matlayo, int* laccfla,
  const Length cmname_len, const Length orname_len) {

  // Equivalent plastic strain bounds
  double eps_p0 = 0.1; // Damage begins
  double eps_pf = 0.8; // Complete failure

  // Access equivalent plastic strain
  double v_array[15] = {0.0};
  int j_array[15] = {0};
  char flgray[45] = {' '};
  int error_code = 0;
  CALL_NAME(getvrm, GETVRM)("PEEQ", v_array, j_array, flgray, 
    &error_code, jmac, jmatyp, matlayo, laccfla, 4, 3);

  // Compute damage if success
  if (error_code == 0) {

    // PEEQ is a scalar, returned at the 0th index
    double eps_p = v_array[0];

    // Compute damage
    double damage = 0.0;
    if (eps_p > eps_p0) {
      damage = (eps_p - eps_p0) / (eps_pf - eps_p0);
    }

    // Clamp damage between 0.0 and 1.05
    damage = std::max(0.0, std::min(1.0, damage));
    field[0] = damage;

    // Store in state variable for viewing in the ODB
    statev[0] = damage;
  }
}