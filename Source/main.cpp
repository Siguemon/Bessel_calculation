#include <iostream>
#include <iomanip>

#include "functions.hpp"

int main(int argc, char* argv[]){
  if (argc < 2){
    std::cout << "Usage : " << argv[0] << " <int n>" << std::endl;
    return 1;
  }

  int n = std::stoi(argv[1]);
  long double eps = 1E-15;

  long double x;

  //sdfjdkfndngfdm


  std::cout << "x\t#iterations\tJ_n(x)" << std::endl; //printing the file title

  //tset asymptotic
  x = 5;

  while (x<500000){
    std::cout << x << '\t' << std::scientific << std::setprecision(20) << bessel_asym(x, n, eps) << std::endl;
    x *= 1.00577;
  }


  //test small
  // x = 0;
  //
  // while (x<20){
  //   std::cout << x << '\t' << std::scientific << std::setprecision(20) << bessel_small(x, n, eps) << std::endl;
  //   x += .01;
  // }


  // total bessel function
  // x = 10;
  // while (x<20){
  //   std::cout << x << '\t' << std::scientific << std::setprecision(20) << bessel(x, n, eps) << std::endl;
  //   x += .01;
  // }

  return 0;
}
