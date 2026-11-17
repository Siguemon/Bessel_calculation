#include <iostream>

#include "functions.hpp"

int main(int argc, char* argv[]){
  if (argc < 2){
    std::cout << "Usage : " << argv[0] << " <double x>" << std::endl;
    return 1;
  }

  int n = std::stoi(argv[1]);
  double eps = 1E-6;

  double x = 20;

  std::cout << "x\t#iterations\tJ_n(x)" << std::endl;

  while (x<100){
    std::cout << x << '\t' << bessel_asym(x, n, eps) << std::endl;
    x += 1E-1;
  }

  return 0;
}
