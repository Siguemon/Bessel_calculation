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
      std::cout << k << '\t'; //display the number of iterations needed to obtain the value for analysis
      return rep;
    }
  }
}


long double bessel_asym(double x, int n, double eps){
  if (x<=0) return NAN;

  long double factor = sqrtl(2./(pi * x));

  long double rep = cosine(x - n*pi/2 - pi/4, eps) - sine(x - n*pi/2 - pi/4, eps) * (4*n*n - 1)/(8*x);

  long double old_term = rep;
  long double old_Pn = 1;
  long double old_Qn = (4*n*n - 1)/(8*x);
  long double old_err = std::abs(old_Qn);

  int k = 1;
  bool flag = 1;

  long double an_ratio_Pn = 1./(2*k)/(2*k-1) * 1./64 * (4*n*n - 1) * (4*n*n - 9);
  long double new_term, an_ratio_Qn, new_Pn, new_Qn, new_err;

  while (flag){
    if (k>1) an_ratio_Pn = 1./(2*k)/(2*k-1) * 1./64 * (4*n*n - (2*k-1)*(2*k-1)) * (4*n*n - (2*k-2)*(2*k-2));
    an_ratio_Qn = 1./(2*k+1)/(2*k) * 1./64 * (4*n*n - (2*k+1)*(2*k+1)) * (4*n*n - (2*k)*(2*k));

    new_Pn = old_Pn * (-1./x/x) * an_ratio_Pn;
    new_Qn = old_Qn * (-1./x/x) * an_ratio_Qn;
    new_err = std::abs(new_Pn) + std::abs(new_Qn);

    new_term = cosine(x - n*pi/2 - pi/4, eps) * new_Pn - sine(x - n*pi/2 - pi/4, eps) * new_Qn;

    // std::cout << factor * new_err << '\t';

    if ((new_err > old_err) or std::abs(new_err) < eps) flag = 0;
    else{
      old_term = new_term;
      rep += new_term;

      old_Pn = new_Pn;
      old_Qn = new_Qn;
      old_err = new_err;

      k++;
    }
  }

  std::cout << k << '\t'; //display the number of iterations needed to obtain the value for analysis
  return factor * rep;
}
