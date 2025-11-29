#include <stdio.h>
#include <stdlib.h>
#include <time.h>

void generate_time_seeded_key()
{
    unsigned int seed = (unsigned int)time(NULL);
    // srand(seed);

    unsigned char key[16];
    for (int i = 0; i < 16; i++)
    {
        key[i] = (unsigned char)(rand() % 256); // Generate byte in range 0-255
    }

    printf("Generated Key: ");
    for (int i = 0; i < 16; i++)
    {
        printf("%02X", key[i]); // Print each byte in hexadecimal format
    }
    printf("Timestamp Seed: %u\n", seed);
}

int main()
{
    generate_time_seeded_key();

    printf("Keys generated without time delay\n");
    printf("\n");
    return 0;
}