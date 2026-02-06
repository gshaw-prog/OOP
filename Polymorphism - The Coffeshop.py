"""
IB Computer Science - Topic B3.2.2
Sample Solution: Coffee Shop Payment System (Polymorphism)
"""

class Payment:
    """The Base/Superclass"""
    def process(self, amount):
        # This is often an abstract method in larger systems
        print(f"Processing a generic payment of £{amount}...")

class CreditCard(Payment):
    """Subclass overriding the process method"""
    def process(self, amount):
        print(f"Credit Card: Authorizing £{amount} with the bank... Transaction Approved.")

class PayPal(Payment):
    """Subclass overriding the process method"""
    def process(self, amount):
        print(f"PayPal: Redirecting to secure login... £{amount} sent from digital wallet.")

# --- POLYMORPHISM IN ACTION ---

def checkout():
    # 1. Create a collection of different object types
    payment_methods = [
        CreditCard(), 
        PayPal(),
        Payment() # Shows the fallback to the base class
    ]
    
    total_bill = 5.50
    
    print("--- Coffee Shop Checkout ---")
    
    # 2. Polymorphic Loop
    # The computer doesn't know the type of 'p' until the loop runs (Dynamic Binding)
    for p in payment_methods:
        p.process(total_bill)

# --- MIMICKING STATIC OVERLOADING (DEFAULT PARAMS) ---

class RefundSystem:
    def issue_refund(self, amount, reason="No reason provided"):
        """
        One method signature that handles two different 'forms' of calls.
        Form 1: issue_refund(10.00)
        Form 2: issue_refund(10.00, "Faulty Product")
        """
        print(f"Refund of £{amount} issued. Reason: {reason}")

if __name__ == "__main__":
    checkout()
    
    print("\n--- Testing Refund (Overloading Mimicry) ---")
    rs = RefundSystem()
    rs.issue_refund(2.50)
    rs.issue_refund(2.50, "Double Charged")