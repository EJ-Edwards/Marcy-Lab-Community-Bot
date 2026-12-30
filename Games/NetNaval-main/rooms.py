import random
from datetime import datetime, timezone

class Room:
    # This is a class variable that stores all active rooms by their PIN
    rooms = {}
    def __init__(self, host_id):
        self.host_id = host_id
        # The host is the first player
        self.players = [host_id]
        # Each player gets their own board, ships, and radar
        self.boards = {host_id: [["~"]*10 for _ in range(10)]}
        self.ships = {host_id: []}
        self.radars = {host_id: [["~"]*10 for _ in range(10)]}
        # Track whose turn it is
        self.turn_index = 0
        # Generate a unique PIN for this room
        self.pin = self.generate_pin()
        # The Discord thread where this game happens
        self.thread_id = None
        # Track when the room was last used for cleanup
        self.last_activity = datetime.now(timezone.utc)
        # Add this room to the global rooms dictionary
        Room.rooms[self.pin] = self

    def touch(self):
        # Update the last activity time when something happens in the room
        self.last_activity = datetime.now(timezone.utc)

    @staticmethod
    def generate_pin():
        # Generate a random 4-digit PIN that isn't already in use
        while True:
            pin = str(random.randint(1000, 9999))
            if pin not in Room.rooms:
                return pin

    @classmethod
    def get_room(cls, pin):
        # Find a room by its PIN
        return cls.rooms.get(str(pin))

    @classmethod
    def get_room_by_thread(cls, thread_id):
        # Find a room by its Discord thread ID
        return next((r for r in cls.rooms.values() if r.thread_id == thread_id), None)

    def add_player(self, player_id):
        # Add a player to the room (max 2 players)
        if len(self.players) >= 2:
            return False
        if player_id not in self.players:
            self.players.append(player_id)
            # Give the new player their own board, ships, and radar
            self.boards[player_id] = [["~"]*10 for _ in range(10)]
            self.ships[player_id] = []
            self.radars[player_id] = [["~"]*10 for _ in range(10)]
        return True

    def remove_player(self, player_id):
        # Remove a player from the room
        if player_id in self.players:
            self.players.remove(player_id)
            # Clean up their board, ships, and radar
            self.boards.pop(player_id, None)
            self.ships.pop(player_id, None)
            self.radars.pop(player_id, None)
            # Adjust turn index if needed
            if self.turn_index >= len(self.players):
                self.turn_index = 0
        # Delete the room if no players are left
        if not self.players:
            del Room.rooms[self.pin]

    def get_current_player(self):
        # Return the player whose turn it is
        if not self.players:
            return None
        return self.players[self.turn_index]

    def switch_turn(self):
        # Switch to the next player's turn
        if len(self.players) > 1:
            self.turn_index = (self.turn_index + 1) % len(self.players)
