// Program: Student Grade Calculator
// This program calculates the average and grade from three subject marks.

import java.util.Scanner;

public class GradeCalculator {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.print("Enter marks for subject 1: ");
        int mark1 = input.nextInt();

        System.out.print("Enter marks for subject 2: ");
        int mark2 = input.nextInt();

        System.out.print("Enter marks for subject 3: ");
        int mark3 = input.nextInt();

        double average = (mark1 + mark2 + mark3) / 3.0;

        System.out.println("Average: " + average);

        if (average >= 90) {
            System.out.println("Grade: A");
        } else if (average >= 75) {
            System.out.println("Grade: B");
        } else if (average >= 60) {
            System.out.println("Grade: C");
        } else if (average >= 40) {
            System.out.println("Grade: D");
        } else {
            System.out.println("Grade: Fail");
        }

        input.close();
    }
}
