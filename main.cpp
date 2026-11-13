#include <iostream>

#include "functions.hpp"

int main(int argc, char* argv[]){
  if (argc < 2){
    std::cout << "Usage : " << argv[0] << " <double x>" << std::endl;
    return 1;
  }

  int n = 1;
  double eps = 1E-6;

  double x = 0;

  while (x<1){
    std::cout << x << '\t' << bessel(x, n, eps) << std::endl;
    x += 1E-2;
  }

  return 0;
}
