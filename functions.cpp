#include "functions.hpp"
#include <iostream>

long double pi = 4 * atan(1);

long int factorial(int n){
  if (n==0) return 1;
  else return n * factorial(n-1);
}

long int truncated_factorial(int n, int k){
  if (n==k) return k;
  else return n * truncated_factorial(n-1, k);
}

// cosine function
long double cosine(double x, double eps){
  if (x>2*pi) return cosine(x - 2*pi, eps);
  else if (x<0) return cosine(x + 2*pi, eps);
  else{
    long double rep = 0;

    long double old_term = 1;
    rep += old_term;

    int k = 1;

    while (1){
      long double new_term = old_term * (-1 * x * x) * 1./(2*k) * 1./(2*k - 1);
      old_term = new_term;

      rep += new_term;
      k++;

      if (std::abs(new_term) < eps) return rep;
    }
  }
}

long double sine(double x, double eps){
  if (x>2*pi) return sine(x - 2*pi, eps);
  else if (x<0) return sine(x + 2*pi, eps);
  else{
    long double rep = 0;

    long double old_term = x;
    rep += old_term;

    int k = 1;

    while (1){
      long double new_term = old_term * (-1 * x * x) * 1./(2*k + 1) * 1./(2*k);
      old_term = new_term;

      rep += new_term;
      k++;

      if (std::abs(new_term) < eps) return rep;
    }
  }
}

// bessel Jn
long double bessel_small(double x, int n, double eps){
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

long double bessel_asym(double x, int n, double eps){
  if (x==0) return 0;

  long double factor = sqrtl(2./(pi * x));
  long double val = cosine(x - n * pi/2 - pi/4, eps) - (4*n*n - 1) * 1./(8*x) * sine(x - n * pi/2 - pi/4, eps);

  return factor * val;
}
