#include <cmath>

long int factorial(int);
long int truncated_factorial(int, int);

long double cosine(long double, long double);
long double sine(long double, long double);

long double bessel_small(long double, int, long double); //for O(x) values
long double bessel_asym(long double, int, long double); //for O(1/x) values using the asympototic development
long double bessel(long double, int, long double); //generalized function that makes the compromise between both
