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
      std::cout << k << '\t';
      return rep;
    }
  }
}


long double bessel_asym(double x, int n, double eps){
  if (x==0) return 0;

  long double factor = sqrtl(2./(pi * x));

  long double rep = cosine(x - n*pi/2 - pi/4, eps) - sine(x - n*pi/2 - pi/4, eps) * (4*n*n - 1)/(8*x);

  long double old_Pn = 1;
  long double old_Qn = (4*n*n - 1)/(8*x);

  int k = 1;

  bool flag = 1;
  long double old_term = 0;

  while (flag){
    long double an_ratio_Pn = 1./(2*k)/(2*k-1) * 1./64 * (4*n*n - (2*k-1)*(2*k-1)) * (4*n*n - (2*k-2)*(2*k-2));
    long double an_ratio_Qn = 1./(2*k+1)/(2*k) * 1./64 * (4*n*n - (2*k+1)*(2*k+1)) * (4*n*n - (2*k)*(2*k));

    long double new_Pn = old_Pn * (-1./x/x) * an_ratio_Pn;
    long double new_Qn = old_Qn * (-1./x/x) * an_ratio_Qn;

    long double new_term = cosine(x - n*pi/2 - pi/4, eps) * new_Pn - sine(x - n*pi/2 - pi/4, eps) * new_Qn;

    if (std::abs(new_term) > std::abs(old_term) and k>1 or std::abs(old_term) < eps){
      std::cout << 'b' << (std::abs(new_term) < std::abs(old_term)) << (std::abs(old_term) < eps) << '\t';
      flag = 0;
    }
    else{
      old_term = new_term;
      rep += new_term;

      k++;
    }
  }

  std::cout << k << '\t';
  return factor * rep;
}
