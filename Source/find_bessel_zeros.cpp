#include "functions.hpp"
#include <iostream>
#include <iomanip>
#include <cmath>

double dichotomy(double lo, double hi, int n, double eps, double sat=int(1E5)){
  if (bessel(lo, n, 1E-15) * bessel(hi, n, 1E-15) > 0 || lo >= hi){
    std::cout << "Wrong arguments : " << lo << ", " << bessel(lo,n,1E-15) << '\t' << hi << ", " << bessel(hi,n,1E-15) << std::endl;
    return 0;
  }

  double mid;
  long double img;
  int k=0;

  while (std::abs(lo - hi) > eps & k<sat){
    k+=1;

    // std::cout << lo << '\t' << hi << '\t' << mid << std::endl;

    mid = (lo + hi)/2;
    img = bessel(mid, n, 1E-15);

    if (img==0) return mid;

    if (bessel(lo,n,1E-5) < 0){//increasing case
      if (img > 0) hi = mid;
      else lo = mid;
    }
    else{//decreasing case
      if (img > 0) lo = mid;
      else hi = mid;
    }
  }
  if (k==sat) std::cout << "Saturation bound reached" << std::endl;

  return mid;
}

////////////////////////////////////////////////////////////////////////////////

int main(int argc, char* argv[]){
  int n = std::stoi(argv[1]);

  double pi = 4 * atan(1);

  double eps = 1E-15;
  double lo = pi/4 * (2*n + 1);

  for (int i=0; i<4; i++){

    double val = dichotomy(lo, lo + pi, n, eps);

    std::cout << std::setprecision(15) << lo << '\t' << lo+pi << '\t' << val << std::endl;

    lo += pi;
  }
  return 0;
}
