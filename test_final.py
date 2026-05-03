from contact import is_valid,option,create_contact,save_contact,find_contact,delete_contacts
import csv

def test_is_valid():
    assert is_valid("+94777721875")==True
    assert is_valid("+14255551212")==True
    assert is_valid("123")==False
    assert is_valid("cat")==False

def create_test_csv(file_name, contacts):
    """Helper function to create a CSV file with given contacts."""
    with open(file_name, mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=["Name", "Number", "Country"])
        writer.writeheader()
        writer.writerows(contacts)


def test_save_contact(tmpdir):
    # Arrange
    file_name = tmpdir.join("test_contacts.csv")
    name = "John Doe"
    number = "+94778069988"
    
    # Act
    save_contact(name, number, file_name)
    
    # Assert
    with open(file_name, mode='r') as file:
        reader = csv.reader(file)
        lines = list(reader)

    assert len(lines) == 2  # Ensure one row is written
    assert lines[0] == ["Name","Number","Country"]
    assert lines[1] == [name, number,"LK"]  # Ensure correct data is written



def test_find_contact(tmpdir):
    # Arrange
    file_name = tmpdir.join("contacts.csv")
    contacts = [
        {"Name": "John Doe", "Number": "+1234567890", "Country": "US"},
        {"Name": "Jane Doe", "Number": "+0987654321", "Country": "UK"},
        {"Name": "Alice Smith", "Number": "+1122334455", "Country": "CA"}
        
    ]
    create_test_csv(file_name, contacts)
    
    # Act
    result = find_contact("John Doe",file_name)
    
    # Assert
    assert "John Doe" in result  # Ensure the contact is found
    assert "+1234567890" in result
    assert "US" in result

def test_delete_contacts(tmpdir):
    # Arrange
    file_name = tmpdir.join("contacts.csv")
    contacts = [
        {"Name": "John Doe", "Number": "+1234567890", "Country": "US"},
        {"Name": "Jane Doe", "Number": "+0987654321", "Country": "UK"},
        {"Name": "Alice Smith", "Number": "+1122334455", "Country": "CA"}
        
    ]
    create_test_csv(file_name, contacts)
    
    
    # Act
    result = delete_contacts("John Doe", file_name)
    
    # Assert
    assert result == "Contact 'John Doe' deleted successfully."
    
    with open(file_name, mode='r') as file:
        reader = csv.reader(file)
        rows = list(reader)
    
    # Check that "John Doe" has been removed
    assert len(rows) == 3  # Header + 2 remaining contacts
    assert all(row[0] != "John Doe" for row in rows[1:])



