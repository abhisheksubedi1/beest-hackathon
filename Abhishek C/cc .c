
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

// Function to generate a random number in a given range [min, max]
int randomInRange(int min, int max) {
    if (min > max) { // Swap if range is reversed
        int temp = min;
        min = max;
        max = temp;
    }
    return (rand() % (max - min + 1)) + min;
}

int main() {
    int min, max;

    printf("Enter minimum value: ");
    if (scanf("%d", &min) != 1) {
        printf("Invalid input.\n");
        return 1;
    }

    printf("Enter maximum value: ");
    if (scanf("%d", &max) != 1) {
        printf("Invalid input.\n");
        return 1;
    }

    // Seed the random number generator with current time
    srand((unsigned int)time(NULL));

    printf("\nGenerating unlimited random numbers between %d and %d...\n", min, max);
    printf("Press Ctrl+C to stop.\n\n");

    while (1) { // Infinite loop
        int num = randomInRange(min, max);
        printf("%d\n", num);
    }

    return 0; // Never reached
}