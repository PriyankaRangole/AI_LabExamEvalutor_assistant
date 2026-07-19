package com.sunbeam.domain;

import java.util.ArrayList;
import java.util.List;

public class Employee {
    private int empId;
    private String name;
    private double salary;
    private String department;
    private List<String> transactions;

    public Employee(int empId, String name, double salary, String department) {
        this.empId = empId;
        this.name = name;
        this.salary = salary;
        this.department = department;
        this.transactions = new ArrayList<>();
        this.transactions.add("Employee created with initial salary: " + salary);
    }

    // Getters and Setters
    public int getEmpId() { return empId; }
    public String getName() { return name; }
    public double getSalary() { return salary; }
    public String getDepartment() { return department; }
    public List<String> getTransactions() { return transactions; }

    public void addBonus(double amount) {
        this.salary += amount;
        this.transactions.add("Bonus Added: +" + amount + " | New Salary: " + this.salary);
    }

    public void deductSalary(double amount) {
        this.salary -= amount;
        this.transactions.add("Salary Deducted: -" + amount + " | New Salary: " + this.salary);
    }

    @Override
    public String toString() {
        return String.format("ID: %d | Name: %-15s | Dept: %-10s | Salary: %.2f", 
                empId, name, department, salary);
    }
}
