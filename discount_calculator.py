def calculate_discount(price, discount_percent):
    """
    Calculates the final price of an item after applying a discount.

    Args:
        price (float): The original price of the item.
        discount_percent (float): The discount percentage.

    Returns:
        float: The final price after the discount, or the original price if
               the discount is less than 20%.
    """
    # Check if the discount is 20% or higher.
    if discount_percent >= 20:
        # Calculate the discounted amount.
        discount_amount = price * (discount_percent / 100)
        # Calculate and return the final price.
        final_price = price - discount_amount
        return final_price
    else:
        # If discount is less than 20%, return the original price.
        return price

def main():
    """
    Prompts the user for input and uses the calculate_discount function.
    """
    print("--- Welcome to the Discount Calculator ---")

    try:
        # Prompt the user for the original price.
        original_price = float(input("Enter the original price of the item: "))
        # Prompt the user for the discount percentage.
        discount_percentage = float(input("Enter the discount percentage (e.g., 25): "))

        # Calculate the final price using the function.
        final_price = calculate_discount(original_price, discount_percentage)

        # Print the final result based on the discount applied.
        if final_price == original_price:
            print("\nNo discount applied.")
            print(f"The original price is: ${original_price:.2f}")
        else:
            print("\nDiscount applied!")
            print(f"The original price was: ${original_price:.2f}")
            print(f"The final price is: ${final_price:.2f}")

    except ValueError:
        print("\nError: Invalid input. Please enter numbers for price and discount.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

# This ensures the code runs only when the script is executed directly.
if __name__ == "__main__":
    main()
