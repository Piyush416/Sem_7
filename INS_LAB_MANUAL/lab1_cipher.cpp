// Online C++ compiler to run C++ program online
#include <iostream>
#include <string>
using namespace std;

string encrypt(string plaintext, int key)
{
    string ciphertext = "";
    for (char &c : plaintext)
    {
        if (isalpha(c))
        {
            char shift = isupper(c) ? 'A' : 'a';
            c = ((c - shift + key) % 26) + shift;
        }
        ciphertext += c;
    }
    return ciphertext;
}

string decrypt(string ciphertext, int key)
{
    return encrypt(ciphertext, 26 - key);
}

int main()
{
    int choice;
    string input, result;
    int key;

    cout << "Choose an option: " << endl;
    cout << "1. Encryption" << endl;
    cout << "2. Decryption" << endl;
    cin >> choice;

    if (choice == 1)
    {
        cout << "Enter the plaintext: ";
        cin.ignore();
        getline(cin, input);
        cout << "Enter the key(integer shift value):";
        cin >> key;
        result = encrypt(input, key);
        cout << "Encrypted text: " << result << endl;
    }
    else if (choice == 2)
    {
        cout << "Enter the ciphertext: ";
        cin.ignore();
        getline(cin, input);
        cout << "Enter the key(integer shift value): ";
        cin >> key;
        result = decrypt(input, key);
        cout << "Decrypted text: " << result << endl;
    }
    else
    {
        cout << "Enter a valid choice " << endl;
    }
    return 0;
}