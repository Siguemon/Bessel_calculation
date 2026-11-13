#include "functions.hpp"
#include <iostream>

long int factorial(int n){
  if (n==0) return 1;
  else return n * factorial(n-1);
}

// bessel Jn
double bessel(double x, int n, double eps){
  double rep = 0;

  double old_term = 1./factorial(n+1) * pow((x/2), n);
  rep += old_term;

  int k = 1;

  while (1){
    double new_term = -1 * old_term/k/(k+n+1) * (x/2) * (x/2);
    old_term = new_term;
    rep += new_term;

    if (std::abs(new_term) < eps){
      // std::cout << k << '\t';
      return rep;
    }

    k++;
  }
}
