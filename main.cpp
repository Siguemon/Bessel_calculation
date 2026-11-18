#include <iostream>
#include <iomanip>

#include "functions.hpp"

int main(int argc, char* argv[]){
  if (argc < 2){
    std::cout << "Usage : " << argv[0] << " <double x>" << std::endl;
    return 1;
  }

  int n = std::stoi(argv[1]);
  double eps = 1E-15;

  long double x = 20;

  std::cout << "x\t#iterations\tJ_n(x)" << std::endl;

  while (x<327680){
    std::cout << x << '\t' << std::setprecision(15) << bessel_asym(x, n, eps) << std::endl;
    x *= 1.01;
  }

  // while (x<10){
  //   std::cout << x << '\t' << std::setprecision(15) << bessel_small(x, n, eps) << std::endl;
  //   x += .01;
  // }

  return 0;
}
