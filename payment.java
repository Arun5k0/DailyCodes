// 1. Define the interface
interface Payment {
    void pay(double amount);
}

// 2. Class implementing the interface for UPI
class UPI implements Payment {
    @Override
    public void pay(double amount) {
        System.out.println("Paid ₹" + amount + " using UPI.");
    }
}

// 3. Another class implementing the same interface for Credit Card
class CreditCard implements Payment {
    @Override
    public void pay(double amount) {
        System.out.println("Paid ₹" + amount + " using Credit Card.");
    }
}

// 4. Main class to run the code
public class Main {
    public static void main(String[] args) {
        Payment p1 = new UPI();
        p1.pay(250.50);

        Payment p2 = new CreditCard();
        p2.pay(1200.00);
    }
}
