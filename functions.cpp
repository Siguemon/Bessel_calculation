#include "functions.hpp"
#include <iostream>

long int factorial(int n){
  if (n==0) return 1;
  else return n * factorial(n-1);
}

// bessel Jn
long double bessel(double x, int n, double eps){
  long double rep = 0;

  long double old_term = pow((.5 * x), n) * 1./factorial(n);
  rep += old_term;

  int k = 1;

  while (1){
    long double new_term = old_term * 1./k * 1./(n+k) * (-.25 * x * x);
    old_term = new_term;

    rep += new_term;
    k++;

    if (std::abs(new_term) < eps){
      // std::cout << k << '\t';
      return rep;
    }
  }
}
