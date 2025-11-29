#include <stdio.h>
#include <stdlib.h>
#define KEYSIZE 16
// 128 bits = 16 bytes
int main()
{
    unsigned
        key[KEYSIZE];
    FILE *urandom = fopen("/dev/urandom", "rb");
    if (!urandom)
    {
        perror("Unable to open /dev/urandom");
        return 1;
    }
    // Read 16 random bytes
    if (fread(key, 1, KEYSIZE, urandom) != KEYSIZE)
    {
        perror("Error reading random bytes");
        fclose(urandom);
        return 1;
    }
    fclose(urandom);
    // Print key in hex
    printf("Generated 128-bit key: ");
    for (int i = 0; i < KEYSIZE; i++)
    {
        printf("%02x", key[i]);
    }
    printf("\n");
    return 0;
}