import sys

def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.

    Args:
        price (float): The original price of the item.
        discount_percent (float): The discount percentage.

    Returns:
        float: The final price after the discount, or the original price if the
               discount is less than 20%.
    """
    # Check if the discount is 20% or higher.
    if discount_percent >= 20.0:
        # If the discount is valid, calculate the final price.
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        # If the discount is less than 20%, return the original price.
        return price

# Main part of the program to interact with the user
def main():
    """
    Prompts the user for price and discount, and prints the final price.
    """
    print("Welcome to the discount calculator!")
    
    try:
        # Get the original price from the user and convert it to a float.
        original_price_input = input("Enter the original price: $")
        original_price = float(original_price_input)
        
        # Get the discount percentage from the user and convert it to a float.
        discount_percent_input = input("Enter the discount percentage: ")
        discount_percent = float(discount_percent_input)

        # Call the function to calculate the final price.
        final_price = calculate_discount(original_price, discount_percent)

        # Print the final result.
        if final_price != original_price:
            print(f"\nOriginal Price: ${original_price:.2f}")
            print(f"Discount Applied: {discount_percent:.2f}%")
            print(f"Final Price: ${final_price:.2f}")
        else:
            print(f"\nOriginal Price: ${original_price:.2f}")
            print(f"Discount not applied (must be 20% or higher).")
            print(f"Final Price: ${final_price:.2f}")

    except ValueError:
        # Handle cases where the user enters non-numeric input.
        print("\nInvalid input. Please enter a valid number for the price and percentage.")
    except Exception as e:
        # Catch any other unexpected errors.
        print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    main()

