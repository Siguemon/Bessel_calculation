#include "functions.hpp"
#include <iostream>

long double pi = 4.L * atan(1.L);

long int factorial(int n){
  if (n==0) return 1;
  else return n * factorial(n-1);
}

long int truncated_factorial(int n, int k){
  if (n==k) return k;
  else return n * truncated_factorial(n-1, k);
}

// cosine function
long double cosine(long double x, long double eps){
  // std::cout << "x : " << x << '\t';
  x = fmodl(x, 2.0L * pi);
  if (x < 0.L) x += 2.L * pi;
  // std::cout << x << std::endl;

  long double rep = 0;

  long double old_term = 1;
  rep += old_term;

  int k = 1;

  while (1){
    long double new_term = old_term * (-1 * x * x) * 1.L/(2*k) * 1.L/(2*k - 1);
    old_term = new_term;

    rep += new_term;
    k++;

    if (std::abs(new_term) < eps) return rep;
  }
}

long double sine(long double x, long double eps){
  if (x>2*pi) return sine(x - 2*pi, eps);
  else if (x<0) return sine(x + 2*pi, eps);
  else{
    long double rep = 0;

    long double old_term = x;
    rep += old_term;

    int k = 1;

    while (1){
      long double new_term = old_term * (-1 * x * x) * 1.L/(2*k + 1) * 1.L/(2*k);
      old_term = new_term;

      rep += new_term;
      k++;

      if (std::abs(new_term) < eps) return rep;
    }
  }
}

// bessel Jn
long double bessel_small(long double x, int n, long double eps){
  long double rep = 0;

  long double old_term = pow((.5L * x), n) * 1.L/factorial(n);
  rep += old_term;

  int k = 1;

  while (1){
    long double new_term = old_term * 1.L/k * 1.L/(n+k) * (-.25L * x * x);
    old_term = new_term;

    rep += new_term;
    k++;

    if (std::abs(new_term) < eps * std::abs(rep)){
      std::cout << k << '\t'; //display the number of iterations needed to obtain the value for analysis
      return rep;
    }
  }
}


long double bessel_asym(long double x, int n, long double eps){
  if (x<=0) return NAN;

  long double factor = sqrtl(2.L/(pi * x));

  // long double rep = cosine(x - n*pi/2 - pi/4, eps) - sine(x - n*pi/2 - pi/4, eps) * (4*n*n - 1)/(8*x);
  long double rep = cosl(x - n*pi/2 - pi/4) - sinl(x - n*pi/2 - pi/4) * (4*n*n - 1)/(8*x);

  long double old_term = rep;
  long double old_Pn = 1;
  long double old_Qn = (4*n*n - 1)/(8*x);
  long double old_err = std::abs(old_Pn) + std::abs(old_Qn);

  int k = 1;
  bool flag = 1;

  long double an_ratio_Pn = 1.L/(2*k)/(2*k-1) * 1.L/64 * (4*n*n - 1) * (4*n*n - 9);
  long double new_term, an_ratio_Qn, new_Pn, new_Qn, new_err;

  while (flag){
    if (k>1) an_ratio_Pn = 1.L/(2*k)/(2*k-1) * 1.L/64 * (4*n*n - (4*k-1)*(4*k-1)) * (4*n*n - (4*k-3)*(4*k-3));
    an_ratio_Qn = 1.L/(2*k+1)/(2*k) * 1.L/64 * (4*n*n - (4*k+1)*(4*k+1)) * (4*n*n - (4*k-1)*(4*k-1));

    new_Pn = old_Pn * (-1.L/x/x) * an_ratio_Pn;
    new_Qn = old_Qn * (-1.L/x/x) * an_ratio_Qn;
    new_err = std::abs(new_Pn) + std::abs(new_Qn);

    // new_term = cosine(x - n*pi/2 - pi/4, eps) * new_Pn - sine(x - n*pi/2 - pi/4, eps) * new_Qn;
    new_term = cosl(x - n*pi/2 - pi/4) * new_Pn - sinl(x - n*pi/2 - pi/4) * new_Qn;

    // if (k<100) std::cout << std::endl << k << '\t' << new_Pn << '\t' << new_Qn << '\t' << factor * new_err << std::endl;

    if ((std::abs(new_Pn) > std::abs(old_Pn)) or (std::abs(new_Qn) > std::abs(old_Qn))) flag = 0;
    else{
      old_term = new_term;
      rep += new_term;

      old_Pn = new_Pn;
      old_Qn = new_Qn;
      old_err = new_err;

      k++;
    }

    if (std::abs(factor * new_err) < eps) flag = 0;
  }

  std::cout << k << '\t'; //display the number of iterations needed to obtain the value for analysis
  return factor * rep;
}

long double bessel(long double x, int n, long double eps){
  if (x<16) return bessel_small(x, n, eps);
  else return bessel_asym(x, n, eps);
}
