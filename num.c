#include <stdio.h>
#include <math.h>

// Function definition
float f(float x)
{
    return x * x;   // Example: f(x) = x^2
}

int main()
{
    float a, b, h, sum, integration;
    int n, i;

    // Input lower and upper limits
    printf("Enter lower limit: ");
    scanf("%f", &a);

    printf("Enter upper limit: ");
    scanf("%f", &b);

    printf("Enter number of subintervals: ");
    scanf("%d", &n);

    // Calculate step size
    h = (b - a) / n;

    // Initialize sum with first and last terms
    sum = f(a) + f(b);

    // Add middle terms
    for(i = 1; i < n; i++)
    {
        sum = sum + 2 * f(a + i * h);
    }

    // Apply trapezoidal formula
    integration = (h / 2) * sum;

    // Display result
    printf("Value of integration = %f\n", integration);

    return 0;
}