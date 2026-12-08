/*
 * PROGRAM 1: Weekly Planner
 *
 * A student needs a simple Weekly Planner System to keep track of their weekly
 * schedule. For each day, the planner stores: name of the day, date of the day
 * (numeric format) and the activity planned for that day.
 *
 * Functions:
 *   read()    - input the details (day name, date, activity) from the user
 *   display() - generate and print the Weekly Activity Report on screen
 */

#include <stdio.h>

char days[7][12] = {"Monday", "Tuesday", "Wednesday", "Thursday", "Friday",
                    "Saturday", "Sunday"};

typedef struct {
    int dd, mm, yy;
} Date;

struct Day {
    char day[12];
    Date date;          // nested structure
    char activity[50];
} planner[7];

void read() {
    printf("\n--- Enter Weekly Schedule ---\n");
    for (int i = 0; i < 7; i++) {
        printf("\n%s - Enter date: (dd/mm/yyyy)", days[i]);
        scanf("%d/%d/%d", &planner[i].date.dd, &planner[i].date.mm, &planner[i].date.yy);
        getchar();
        printf("Activity: ");
        scanf(" %[^\n]", planner[i].activity);
    }
    printf("Schedule saved!\n");
}

void display() {
    printf("\n========== WEEKLY REPORT ==========\n");
    printf("%-12s %-6s %s\n", "Day", "Date", "Activity");
    printf("===================================\n");
    for (int i = 0; i < 7; i++) {
        printf("%-12s %d/%d/%d %s\n", days[i],
               planner[i].date.dd, planner[i].date.mm, planner[i].date.yy,
               planner[i].activity);
    }
    printf("===================================\n");
}

int main() {
    int choice;
    printf("=== WEEKLY PLANNER ===\n");
    while (1) {
        printf("\n1.Enter Schedule 2.Display Report 3.Exit\nChoice: ");
        scanf("%d", &choice);
        switch (choice) {
            case 1: read(); break;
            case 2: display(); break;
            case 3: printf("Goodbye!\n"); return 0;
            default: printf("Invalid choice!\n");
        }
    }
}
