#include <stdio.h>
#include <openssl/bn.h>
#define NBITS 256
void printBN(char *msg, BIGNUM *a)
{
    /* Use BN_bn2hex(a) for hex string
    Use BN_bn2dec(a) for decimal string*/
    char *number_str = BN_bn2hex(a);
    printf("%s %s\n", msg, number_str);
    OPENSSL_free(number_str);
}
int main()
{
    BN_CTX *ctx = BN_CTX_new();
    BIGNUM *s = BN_new();
    BIGNUM *n = BN_new();
    BIGNUM *e = BN_new();
    BIGNUM *message = BN_new();
    // Initialize
    BN_hex2bn(&s, "980d1eeae823eeffe5733e28a3ba396921170c5ae129244a311299932895486cad1b5cc4916e084fba6135896e1e85df36a6ff1b9dfde98f6978fa5adae17fb8302eb05d822f19e0be3b6ca7a106be2410f77b5c01cdb18cc1d967890c38a695f8ed917374dd5dc5f1394375ba9d8de01d52f4fe0254ca618abc03d62043b2cc50d7c49c36001faf0104951ff019b958988398338be7102b3b6557471c6b23be70e250769dd5ec8b0bf12b3c436136a9de67b1c4d909b53cccf37dc9590587ce1dbef38ab4d5dcb1024864b6e4abfc07da6e5b14b712d2935dcfb3a5b7367db1b877dcdd03333342b4bc85872b7429da239d1d5fa014ac2a54dbb39b1f929e52");
    BN_hex2bn(&n, "00dc56070e0277c7f83a977c0fa4568d8d6426387d159707db6a8fdf7e654dcc16ba8f847f67c1ac35c7468395dbc1e5ff4b560c32a4b6ba9f55595a7f115b685838bd6d79c079ff89cdd2c70aba63d7edd89587421a844c0705b5e24eece883badd768fc79deb1159c6bb8914563f0fcfba16b9135a95abac5521576a4057eb8b992778502791e08c5f23b760f5ab1278bdee079923d03ef643bd81214c053203ce47cd5dec7cb33cec851c6894dab121406528003dc399adfb3142bd1ec51707d27422db2a62c29dba2e614896e9ec0ea3ba2a7f642b41c6d37e81b80f8ed70373ba81d04f32c5c7abe0f0c0a85a1710f796b6021ddaac646fbdb95ba818f511");
    BN_hex2bn(&e, "65537");
    // Signing
    BN_mod_exp(message, s, e, n, ctx);
    printBN("Message =", message);
    return 0;
}