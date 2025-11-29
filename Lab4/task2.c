/*
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#define KEYSIZE 16
void main()
{
    int i;
    int j;
    FILE *f;
    char key[KEYSIZE];
    // int value1 = 1523979529;
    // int value2 = 1523986729;
    int value1 = 1524013729;
    int value2 = 1524020929;
    // use the output of the previous step as value1 and value2 respectively
    // value1 = output of date -d "2018-04-17 21:08:49" +%s ;
    // value2 = output of date -d "2018-04-17 23:08:49" +%s ;
    f = fopen("keys.txt", "w");
    for (j = value1; j <= value2; j++)
    {
        srand(j);
        for (i = 0; i < KEYSIZE; i++)
        {
            key[i] = rand() % 256;
            fprintf(f, "%.2x", (unsigned char)key[i]);
        }
        fprintf(f, "\n");
        printf("Key generated with seed %d\n", j);
    }
}
*/

#include <stdio.h>
#include <stdlib.h>

#define KEYSIZE 16

int main()
{
    int i, j;
    FILE *f;
    unsigned char key[KEYSIZE];
    int value1 = 1524013729; // Start timestamp
    int value2 = 1524020929; // End timestamp

    f = fopen("keys.txt", "w");
    if (!f)
    {
        printf("Error opening keys.txt for writing.\n");
        return 1;
    }

    for (j = value1; j <= value2; j++)
    {
        srand(j);
        for (i = 0; i < KEYSIZE; i++)
        {
            key[i] = rand() % 256;
            fprintf(f, "%02x", key[i]);
        }
        fprintf(f, "\n");
    }

    fclose(f);
    printf("Keys generated and written to keys.txt\n");
    return 0;
}