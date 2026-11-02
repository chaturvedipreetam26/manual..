/*
 * PROGRAM 4: Calculator Application
 *
 * In modern calculators, mathematical expressions are usually entered in infix
 * notation, where operators are written between operands (e.g., 3 + 4 * 2).
 * However, calculators and computer systems evaluate these expressions more
 * efficiently in postfix notation, where operators follow operands
 * (e.g., 3 4 2 * +).
 *
 * This C program converts any valid infix expression into its equivalent
 * postfix expression. It supports alphanumeric operands and the operators:
 * -, +, *, /, %, ^.
 */

#include <stdio.h>
#include <string.h>
#define MAX_ELE 30

/* Stack (in-stack) precedence */
int f(char s)
{
    switch (s)
    {
        case '+':
        case '-': return 2;
        case '*':
        case '/': return 4;
        case '$':
        case '^': return 5;
        case '(': return 0;
        case '#': return -1;
        default: return 8;
    }
}

/* Input (incoming) precedence */
int g(char s)
{
    switch (s)
    {
        case '+':
        case '-': return 1;
        case '*':
        case '/': return 3;
        case '$':
        case '^': return 6;
        case '(': return 9;
        case ')': return 0;
        default: return 7;
    }
}

int main()
{
    char c, s[MAX_ELE] = {'#'};
    char inf[MAX_ELE];
    char pf[MAX_ELE];
    int top = 0, i, j = 0; // top=0 because '#' is already stored in stack

    printf("enter the infix expression\n");
    scanf("%s", inf);
    for (i = 0; i < strlen(inf); i++)
    {
        c = inf[i];
        // STEP 1
        while (f(s[top]) > g(c))
        {
            pf[j] = s[top];
            j++;
            top--;
        }
        // STEP 2
        if (f(s[top]) != g(c))
            s[++top] = c;
        else
            top--;
    }
    for (; s[top] != '#'; top--)
        pf[j++] = s[top];
    pf[j] = '\0';
    printf("the postfix expression:%s\n", pf);

    return 0;
}
