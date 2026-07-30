#include <omi_for_c.h>
#include <cmath>

extern "C" void FOR_NAME(dload,DLOAD) (double* f, int* kstep, 
    int* kinc, double* time, int* noel, int* npt, int* layer,                                 
    int* kspt, double* coords, int* jltyp, char* sname,                               
    const Length sname_len) {
    
    // Define parameters
    double pMax = 100.0;
    double L = 5.0; 
    
    // Set variables
    double xCoord = coords[0];
    double stepTime = time[0];
    
    // Compute spatial variation
    double spatialFactor = 1.0 - std::pow(xCoord/L, 2.0);
    
    // Clamp minimum to zero
    if (spatialFactor < 0.0) {
        spatialFactor = 0.0;
    }
    
    // Set the distributed load
    *f = pMax * spatialFactor * stepTime;
}