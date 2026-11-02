/*
 * PROGRAM 2: Pattern Matching
 *
 * A publishing company is developing a simple tool to edit documents by
 * replacing certain words or phrases. Find-and-replace on text without using
 * built-in string functions.
 *   a. Read a main string (STR), a pattern string (PAT), and a replacement
 *      string (REP) from the user.
 *   b. Search the main string for all occurrences of PAT.
 *   c. Replace every occurrence of PAT in STR with REP.
 *   d. If PAT does not exist in STR, display an appropriate message.
 */

#include <stdio.h>

int strLen(char s[]) {
    int i = 0;
    while (s[i]) i++;
    return i;
}

int findPattern(char str[], char pat[], int pos) {
    int sLen = strLen(str), pLen = strLen(pat);
    for (int i = pos; i <= sLen - pLen; i++) {
        int j = 0;
        while (j < pLen && str[i + j] == pat[j]) j++;
        if (j == pLen) return i;
    }
    return -1;
}

void findReplace(char str[], char pat[], char rep[]) {
    char result[1000];
    int sLen = strLen(str), pLen = strLen(pat), rLen = strLen(rep);
    int i = 0, r = 0, count = 0;

    while (i < sLen) {
        if (findPattern(str, pat, i) == i) {
            for (int j = 0; j < rLen; j++) result[r++] = rep[j];
            i += pLen;
            count++;
        } else {
            result[r++] = str[i++];
        }
    }
    result[r] = '\0';

    if (count > 0) {
        printf("\nReplaced %d occurrence(s)\n", count);
        printf("Result: %s\n", result);
        for (int j = 0; j <= r; j++) str[j] = result[j];
    } else {
        printf("\nPattern '%s' not found\n", pat);
    }
}

void readInput(char str[], int size, char msg[]) {
    printf("%s", msg);
    fgets(str, size, stdin);
    if (str[strLen(str) - 1] == '\n') str[strLen(str) - 1] = '\0';
}

int main() {
    char str[500], pat[100], rep[100];

    printf("=== FIND AND REPLACE TOOL ===\n\n");
    readInput(str, 500, "Enter main string: ");
    readInput(pat, 100, "Enter pattern: ");
    readInput(rep, 100, "Enter replacement: ");

    printf("\nProcessing...\n");
    findReplace(str, pat, rep);

    return 0;
}
