# CONTACT BOOK
#### Video Demo: <url>
#### Description

### Project Description: Contact Book Application

This project is a Python-based command-line contact book application that allows users to manage their contacts efficiently. The application provides functionalities to create, search, view, and delete contacts stored in a CSV file. Additionally, the project includes a suite of tests to ensure the correctness of the core functions using `pytest`.

#### Features:

1. **Create a New Contact:**
   - Users can add a new contact by entering a name and phone number with a country code.
   - The application validates the phone number using the `phonenumbers` library and automatically determines the country based on the phone number.
   - Contacts are saved to a CSV file (`contact_card.csv`).

2. **Search for a Contact:**
   - Users can search for a contact by entering a name or phone number.
   - The application displays the contact's details in a tabulated format if found; otherwise, it returns an error message.

3. **View Contact Book:**
   - Users can view the entire contact book, displaying all saved contacts in a well-formatted table.

4. **Delete a Contact:**
   - Users can delete a contact by specifying the contact's name or phone number.
   - The application removes the contact from the CSV file if found; otherwise, it returns an appropriate message.

5. **User Interface:**
   - The application features a text-based menu using the `pyfiglet` library for stylized text and `tabulate` for formatted tables.
   - Users can navigate through the options to perform different tasks.

6. **Robust Error Handling:**
   - The application handles various errors, such as invalid input, file not found, and invalid phone numbers.

#### Testing:

The project includes a test suite built with `pytest` to ensure the reliability and accuracy of the core functions:

1. **Test `is_valid`:**
   - Validates phone numbers using different test cases to check the correctness of the phone number validation logic.

2. **Test `save_contact`:**
   - Verifies that contacts are correctly saved to the CSV file, including validating the content and structure of the saved data.

3. **Test `find_contact`:**
   - Ensures that the application can accurately find and return contact details based on the search query.

4. **Test `delete_contacts`:**
   - Confirms that the application can delete contacts and correctly update the CSV file.

### How to Run:

1. **Install Dependencies:**
   - Install the necessary Python libraries using the following command:
     
    pip install -r requirements.txt
   

2. **Run the Application:**
   - Execute the main script to start the contact book:
     
    python contact.py
    

3. **Run Tests:**
   - Use `pytest` to run the tests and validate the functionality:
    
    pytest
    

### Conclusion:

This project serves as a practical example of a command-line contact management application, combining user-friendly interaction with robust backend logic. The integrated tests ensure that the core features work as expected, making it a reliable tool for managing personal contacts.