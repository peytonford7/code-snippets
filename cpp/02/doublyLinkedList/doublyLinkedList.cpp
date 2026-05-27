// ----------------------------
// Doubly Linked List Example
// ----------------------------

#include <iostream>
using namespace std;

//Node Structure
struct Node {
    int data;
    Node * next;
    Node * prev;
};

//Insert Node At End
void insert(Node * &head, int data) {
    Node * newNode = new Node();
    newNode -> data = data;
    newNode -> next = nullptr;
    newNode -> prev = nullptr;

    if (head == nullptr) {
        head = newNode;
        return;
    }

    Node * temp = head;
    while (temp -> next != nullptr)
        temp = temp -> next;

    temp -> next = newNode;
    newNode -> prev = temp;
}

//Print List Forwards
void printForwards(Node * head) {
    Node * temp = head;
    while (temp != nullptr) {
        cout << temp -> data << " <-> ";
        temp = temp -> next;
    }
    cout << "Null" << endl;
}

//Print List Backwards
void printBackwards(Node * head) {
    if (head == nullptr) return;

    Node * temp = head;
    while (temp -> next != nullptr)
        temp = temp -> next;

    while (temp != nullptr) {
        cout << temp -> data << " <-> ";
        temp = temp -> prev;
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

    cout << "Forward: ";
    printForwards(head);

    cout << "Backward: ";
    printBackwards(head);

    deleteList(head);
    return 0;
}