
# Node class represents one song
class Node:
    def __init__(self, song_id, song_name):
        self.song_id = song_id
        self.song_name = song_name
        self.next = None


# Linked List class manages all songs
class LinkedList:
    def __init__(self):
        self.head = None

    # 1. Insert a song at the end
    def insert(self, song_id, song_name):
        new_node = Node(song_id, song_name)

        # If the list is empty, make new node the head
        if self.head is None:
            self.head = new_node
            return

        # Start from the first node
        temp = self.head

        # Move until the last node
        # IMPORTANT: Use temp.next, NOT temp
        while temp.next is not None:
            temp = temp.next

        # Attach new node after the last node
        temp.next = new_node

        # YOUR LIKELY MISTAKE:
        # If you write while temp is not None,
        # temp becomes None after the last node.
        # Then temp.next = new_node causes an error.
        # This could explain why your third insertion failed.

    # 2. Insert a song at any position (1-based position)
    def insert_position(self, song_id, song_name, position):
        new_node = Node(song_id, song_name)

        # Position must be at least 1
        if position < 1:
            print("Invalid Position")
            return

        # Insert at the first position
        if position == 1:
            new_node.next = self.head
            self.head = new_node
            return

        temp = self.head
        count = 1

        # Move to the node before the required position
        while temp is not None and count < position - 1:
            temp = temp.next
            count = count + 1

        # Check if the position is valid
        if temp is None:
            print("Invalid Position")
            return

        # Connect the new node to the next node
        new_node.next = temp.next

        # Connect previous node to the new node
        temp.next = new_node

    # 3. Search for a song using its name
    def search(self, name):
        temp = self.head

        while temp is not None:

            # Compare song names
            if temp.song_name.lower() == name.lower():
                print("Song Found")
                print("Song ID:", temp.song_id)
                print("Song Name:", temp.song_name)
                return

            temp = temp.next

        print("Song Not Found")

    # 4. Reverse the linked list
    def reverse(self):
        prev = None
        current = self.head

        while current is not None:

            # Store the next node before changing links
            next_node = current.next

            # Reverse the current node's link
            current.next = prev

            # Move prev and current one step forward
            prev = current
            current = next_node

        # Update head to the new first node
        self.head = prev

        print("Playlist Reversed")

    # 5. Display all songs
    def display(self):
        if self.head is None:
            print("Playlist is Empty")
            return

        temp = self.head

        while temp is not None:
            print("Song ID:", temp.song_id)
            print("Song Name:", temp.song_name)
            print("-------------------")

            temp = temp.next

    # 6. Count the total number of songs
    def count(self):
        temp = self.head
        total = 0

        while temp is not None:
            total = total + 1
            temp = temp.next

        print("Total Songs:", total)

    # 7. Delete a song using its ID
    def delete(self, key):

        # Check whether playlist is empty
        if self.head is None:
            print("Playlist is Empty")
            return

        # Delete the first song if its ID matches
        if self.head.song_id == key:
            self.head = self.head.next
            print("Song Deleted")
            return

        temp = self.head

        # Search for the song to delete
        while temp.next is not None:

            if temp.next.song_id == key:

                # Skip the node to delete it
                temp.next = temp.next.next

                print("Song Deleted")
                return

            temp = temp.next

        print("Song Not Found")


# Main program
obj = LinkedList()

# Insert songs
obj.insert(101, "Perfect")
obj.insert(102, "Believer")
obj.insert(103, "Night Changes")

# Display playlist
print("\nAll Songs:")
obj.display()

# Insert at position
obj.insert_position(104, "Shape of You", 2)

# Search by song name
print("\nSearching:")
obj.search("Believer")

# Count songs
print("\nCounting Songs:")
obj.count()

# Reverse playlist
print("\nReversing Playlist:")
obj.reverse()

# Display reversed playlist
obj.display()

# Delete using song ID
print("\nDeleting Song:")
obj.delete(102)

# Display final playlist
print("\nFinal Playlist:")
obj.display()
