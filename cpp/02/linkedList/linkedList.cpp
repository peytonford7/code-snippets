// ----------------------------
// Linked List Example
// ----------------------------

#include <iostream>
using namespace std;

//Node Structure
struct Node {
    int data;
    Node * next;
};

//Insert Node At End
void insert(Node * &head, int value) {
    Node * newNode = new Node();
    newNode -> data = value;
    newNode -> next = nullptr;

    if (head == nullptr) {
        head = newNode;
        return;
    }

    Node * temp = head;
    while (temp -> next != nullptr)
        temp = temp -> next;

    temp -> next = newNode;
}

//Print List
void printList(Node * head) {
    Node * temp = head;
    while (temp != nullptr) {
        cout << temp -> data << " -> ";
        temp = temp -> next;
    }
    cout << "Null" << endl;
}

//Delete List
void deleteList(Node * &head) {
    Node * current = head;
    while (current != nullptr) {
        Node * nextNode = current -> next;
        delete current;
        current = nextNode;
    }
    head = nullptr;
}

int main() {
    Node * head = nullptr;

    insert(head, 10);
    insert(head, 20);
    insert(head, 30);

    cout << "Linked List: ";
    printList(head);

    deleteList(head);
    return 0;
}