package com.sunbeam.main;

import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;
import java.util.stream.Collectors;
import com.sunbeam.exceptions.*;
import com.sunbeam.domain.*;

public class PayrollSystemApp {
    private static List<Employee> employeeList = new ArrayList<>();

    // Helper method to find employee by ID
    private static Employee findEmployee(int empId) throws EmployeeNotFoundException {
        return employeeList.stream()
                .filter(e -> e.getEmpId() == empId)
                .findFirst()
                .orElseThrow(() -> new EmployeeNotFoundException("Error: Employee with ID " + empId + " not found."));
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int choice = 0;

        System.out.println("=== Employee Payroll System ===");
        
        do {
            System.out.println("\n--- Menu ---");
            System.out.println("1. Add Employee");
            System.out.println("2. Add Bonus");
            System.out.println("3. Deduct Salary");
            System.out.println("4. Print All Employees");
            System.out.println("5. Display by Department");
            System.out.println("6. Transaction History");
            System.out.println("7. Top K Employees");
            System.out.println("8. Exit");
            System.out.print("Enter your choice: ");
            
            try {
                choice = sc.nextInt();
                switch (choice) {
                    case 1: // Add Employee
                        System.out.print("Enter Employee ID: ");
                        int id = sc.nextInt();
                        sc.nextLine(); // Clear buffer
                        
                        // Validation: Check duplicate ID
                        for (Employee e : employeeList) {
                            if (e.getEmpId() == id) {
                                throw new DuplicateEmployeeException("Error: Employee ID " + id + " already exists.");
                            }
                        }

                        System.out.print("Enter Name: ");
                        String name = sc.nextLine();
                        System.out.print("Enter Salary: ");
                        double sal = sc.nextDouble();
                        sc.nextLine(); // Clear buffer
                        
                        // Validation: Initial salary check
                        if (sal < 0) {
                            throw new InvalidAmountException("Error: Initial salary cannot be negative.");
                        }

                        System.out.print("Enter Department: ");
                        String dept = sc.nextLine();

                        employeeList.add(new Employee(id, name, sal, dept));
                        System.out.println("Employee added successfully!");
                        break;

                    case 2: // Add Bonus
                        System.out.print("Enter Employee ID: ");
                        int bonusId = sc.nextInt();
                        Employee bEmp = findEmployee(bonusId); // Validation: Check if exists

                        System.out.print("Enter Bonus Amount: ");
                        double bonus = sc.nextDouble();
                        
                        // Validation: Positive non-zero amount
                        if (bonus <= 0) {
                            throw new InvalidAmountException("Error: Bonus amount must be greater than zero.");
                        }

                        bEmp.addBonus(bonus);
                        System.out.println("Bonus added successfully!");
                        break;

                    case 3: // Deduct Salary
                        System.out.print("Enter Employee ID: ");
                        int deductId = sc.nextInt();
                        Employee dEmp = findEmployee(deductId); // Validation: Check if exists

                        System.out.print("Enter Deduction Amount: ");
                        double deduction = sc.nextDouble();
                        
                        // Validation: Check invalid amount
                        if (deduction <= 0) {
                            throw new InvalidAmountException("Error: Deduction amount must be greater than zero.");
                        }
                        // Validation: Ensure remaining salary won't be negative
                        if (dEmp.getSalary() - deduction < 0) {
                            throw new InsufficientSalaryException("Error: Deduction exceeds current salary. Net balance cannot be negative.");
                        }

                        dEmp.deductSalary(deduction);
                        System.out.println("Salary deducted successfully!");
                        break;

                    case 4: // Print All Employees
                        if (employeeList.isEmpty()) {
                            System.out.println("No employees found.");
                        } else {
                            System.out.println("\n--- All Employees ---");
                            employeeList.forEach(System.out::println);
                        }
                        break;

                    case 5: // Display by Department
                        sc.nextLine(); // Clear buffer
                        System.out.print("Enter Department Name: ");
                        String dName = sc.nextLine();
                        
                        List<Employee> deptEmployees = employeeList.stream()
                                .filter(e -> e.getDepartment().equalsIgnoreCase(dName))
                                .collect(Collectors.toList());

                        if (deptEmployees.isEmpty()) {
                            System.out.println("No employees found in department: " + dName);
                        } else {
                            System.out.println("\n--- Department: " + dName + " ---");
                            deptEmployees.forEach(System.out::println);
                        }
                        break;

                    case 6: // Transaction History
                        System.out.print("Enter Employee ID: ");
                        int histId = sc.nextInt();
                        Employee hEmp = findEmployee(histId); // Validation: Check if exists

                        System.out.println("\n--- Transaction History for " + hEmp.getName() + " ---");
                        hEmp.getTransactions().forEach(System.out::println);
                        break;

                    case 7: // Top K Employees
                        System.out.print("Enter Minimum Salary cutoff (X): ");
                        double minSalary = sc.nextDouble();
                        System.out.print("Enter number of top employees to fetch (K): ");
                        int k = sc.nextInt();

                        if (k <= 0) {
                            throw new InvalidAmountException("Error: Value of K must be greater than zero.");
                        }

                        List<Employee> topK = employeeList.stream()
                                .filter(e -> e.getSalary() >= minSalary)
                                .sorted((e1, e2) -> Double.compare(e2.getSalary(), e1.getSalary())) // Descending
                                .limit(k)
                                .collect(Collectors.toList());

                        if (topK.isEmpty()) {
                            System.out.println("No employees match the criteria.");
                        } else {
                            System.out.println("\n--- Top " + k + " Employees (Salary >= " + minSalary + ") ---");
                            topK.forEach(System.out::println);
                        }
                        break;

                    case 8:
                        System.out.println("Exiting Payroll System. Goodbye!");
                        break;

                    default:
                        System.out.println("Invalid Option! Please enter a value between 1 and 8.");
                }
            } catch (Exception e) {
                // Catches all custom exception messages thrown from within validations
                System.out.println(e.getMessage());
                sc.nextLine(); // Clear Scanner token stream on exceptions
            }
        } while (choice != 8);

        sc.close();
    }
}
