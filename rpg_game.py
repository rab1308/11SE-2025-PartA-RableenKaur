class StationItem:
    """
    Parent class for all items that can be picked up by the player.
    Demonstrates inheritance - this is the base class that other items inherit from.
    
    Required attributes as per specification:
        _name (str): The name of the item (encapsulation - private attribute)
        _description (str): Basic description of the item (encapsulation - private attribute)
    """
    
    def __init__(self, name, description):
        """
        Constructor method - initializes a new StationItem object.
        Demonstrates encapsulation by using private attributes.
        
        Args:
            name (str): The name to give this item
            description (str): A basic description of the item
        """
        self._name = name
        self._description = description
    
    def examine(self):
        """
        Virtual method that returns item description.
        This method is designed to be overridden by subclasses (polymorphism).
        Base implementation returns the basic description.
        
        Returns:
            str: Description text for the item
        """
        return self._description


class DiagnosticTool(StationItem):
    """
    Subclass of StationItem - demonstrates inheritance.
    Tool used specifically to repair maintenance droids.
    Overrides examine() method to show polymorphism.
    """
    
    def __init__(self):
        """
        Constructor for DiagnosticTool.
        Calls parent constructor using super() - proper inheritance technique.
        """
        super().__init__("Diagnostic Tool", "A sophisticated diagnostic device")
    
    def examine(self):
        """
        Override the parent's examine method - demonstrates polymorphism.
        Provides specific description with gameplay hint.
        
        Returns:
            str: Specific description hint for the diagnostic tool
        """
        return "This diagnostic tool seems designed to interface with maintenance droids."


class EnergyCrystal(StationItem):
    """
    Subclass of StationItem - demonstrates inheritance.
    Volatile crystal that provides energy for the mission.
    Also overrides examine() method for polymorphism.
    """
    
    def __init__(self):
        """
        Constructor for EnergyCrystal.
        Uses super() to properly initialize parent class attributes.
        """
        super().__init__("Energy Crystal", "A pulsing energy source")
    
    def examine(self):
        """
        Override parent examine method - polymorphism in action.
        Emphasizes the dangerous nature of the crystal.
        
        Returns:
            str: Description emphasizing the crystal's volatile energy
        """
        return "The crystal pulses with an unstable, vibrant energy."


class Location:
    """
    Represents a physical location in the game world.
    Demonstrates encapsulation by managing its own state.
    
    Required attributes as per specification:
        name (str): Location name
        description (str): Location description  
        exits (dict): Dictionary of direction -> Location mappings
        has_tool (bool): Whether diagnostic tool is present
        has_crystal (bool): Whether energy crystal is present
        droid_present (bool): Whether maintenance droid is blocking
    """
    
    def __init__(self, name, description):
        """
        Initialize a new location with default state.
        
        Args:
            name (str): The name of this location
            description (str): Descriptive text about this location
        """
        self.name = name
        self.description = description
        self.exits = {}  # Dictionary: direction string -> Location object
        self.has_tool = False
        self.has_crystal = False
        self.droid_present = False
    
    def add_exit(self, direction, other_location):
        """
        Create a directional connection to another location.
        Encapsulation - controlled way to modify exits.
        
        Args:
            direction (str): Direction name ("east", "west", etc.)
            other_location (Location): Destination location object
        """
        self.exits[direction] = other_location
    
    def describe(self):
        """
        Generate complete formatted description of current location.
        Shows all relevant information: location details, items, exits.
        Encapsulation - location handles its own display logic.
        
        Returns:
            str: Formatted description including items and available exits
        """
        desc = f"\n=== {self.name} ===\n{self.description}\n"
        
        # Show items present using conditional logic
        if self.has_tool:
            desc += "You see a diagnostic tool here.\n"
        if self.has_crystal:
            desc += "You see an energy crystal here.\n"
        if self.droid_present:
            desc += "A maintenance droid blocks the way!\n"
        
        # Show available exits
        if self.exits:
            exit_list = ", ".join(self.exits.keys())
            desc += f"Exits: {exit_list}"
        else:
            desc += "No exits available."
            
        return desc
    
    def remove_tool(self):
        """
        Remove diagnostic tool from this location if present.
        Encapsulation - location controls its own state changes.
        
        Returns:
            bool: True if tool was present and removed, False otherwise
        """
        if self.has_tool:
            self.has_tool = False
            return True
        return False
    
    def remove_crystal(self):
        """
        Remove energy crystal from this location if present.
        
        Returns:
            bool: True if crystal was present and removed, False otherwise
        """
        if self.has_crystal:
            self.has_crystal = False
            return True
        return False
    
    def set_droid_present(self, flag):
        """
        Set whether the maintenance droid is present.
        Controlled access to droid_present state.
        
        Args:
            flag (bool): True if droid should be present, False otherwise
        """
        self.droid_present = flag


class DamagedMaintenanceDroid:
    """
    Represents a maintenance droid that blocks movement until repaired.
    Simple class demonstrating state management and encapsulation.
    
    Required attributes:
        blocking (bool): Whether the droid is currently blocking passage
    """
    
    def __init__(self):
        """
        Initialize a new damaged droid in blocking state.
        """
        self.blocking = True
    
    def repair(self):
        """
        Repair the droid, changing its state to non-blocking.
        State modification method.
        """
        self.blocking = False
    
    def is_blocking(self):
        """
        Check if droid is currently blocking passage.
        Encapsulation - provides controlled access to internal state.
        
        Returns:
            bool: True if droid is blocking, False if repaired
        """
        return self.blocking


class Player:
    """
    Represents the player character and tracks all game state.
    Central class demonstrating composition and encapsulation.
    
    Required attributes as per specification:
        current_location (Location): Reference to current Location object
        has_tool (bool): Whether player possesses the diagnostic tool
        has_crystal (bool): Whether player possesses the energy crystal
        score (int): Current game score
        hazard_count (int): Number of hazards encountered
    """
    
    def __init__(self, starting_location):
        """
        Initialize player at specified starting location.
        
        Args:
            starting_location (Location): Where the player begins
        """
        self.current_location = starting_location  # Composition
        self.has_tool = False
        self.has_crystal = False
        self.score = 0
        self.hazard_count = 0
    
    def move(self, direction):
        """
        Attempt to move player in specified direction.
        Handles exit checking and droid blocking logic.
        Critical for Golden Path sequence.
        
        Args:
            direction (str): Direction to attempt movement
            
        Returns:
            tuple: (success_bool, message_string)
        """
        direction = direction.lower()
        
        # Check if exit exists
        if direction not in self.current_location.exits:
            return False, "You can't go that way."
        
        # CRITICAL: Check droid blocking for hazard counting
        # Only blocks when moving east from Maintenance Tunnels
        if (direction == "east" and 
            self.current_location.name == "Maintenance Tunnels" and 
            self.current_location.droid_present):
            self.hazard_count += 1
            return False, "The maintenance droid blocks your way! Hazard encountered."
        
        # Movement allowed - update location
        self.current_location = self.current_location.exits[direction]
        return True, f"You move {direction}."
    
    def pick_up_tool(self):
        """
        Attempt to pick up diagnostic tool from current location.
        Awards 10 points as per specification.
        
        Returns:
            tuple: (success_bool, message_string)
        """
        if self.current_location.remove_tool():
            self.has_tool = True
            self.score += 10  # Golden Path scoring
            return True, "You pick up the diagnostic tool. (+10 points)"
        return False, "There's no tool here."
    
    def use_tool_on_droid(self):
        """
        Use diagnostic tool to repair the maintenance droid.
        Awards 20 points and removes droid blocking.
        Critical for Golden Path progression.
        
        Returns:
            tuple: (success_bool, message_string)
        """
        if not self.has_tool:
            return False, "You don't have a diagnostic tool."
        
        if not self.current_location.droid_present:
            return False, "There's no droid here to repair."
        
        # Repair successful - remove droid and award points
        self.current_location.set_droid_present(False)
        self.score += 20  # Golden Path scoring
        return True, "You use the diagnostic tool to repair the droid. The droid powers down and moves away. (+20 points)"
    
    def pick_up_crystal(self):
        """
        Pick up the energy crystal from current location.
        Awards 50 points - highest individual point value.
        
        Returns:
            tuple: (success_bool, message_string)
        """
        if self.current_location.remove_crystal():
            self.has_crystal = True
            self.score += 50  # Golden Path scoring
            return True, "You carefully pick up the pulsing energy crystal. (+50 points)"
        return False, "There's no crystal here."
    
    def get_status(self):
        """
        Return formatted string showing current game status.
        Required for status command functionality.
        
        Returns:
            str: Formatted status showing score and hazards
        """
        return f"Score: {self.score}, Hazards: {self.hazard_count}"


class GameController:
    """
    Main controller class managing the entire game.
    Demonstrates composition - contains and coordinates all other objects.
    Implements the main game loop and command processing.
    
    Required attributes as per specification:
        maintenance_tunnels (Location): Starting location
        docking_bay (Location): Goal location with crystal
        droid (DamagedMaintenanceDroid): The blocking droid
        player (Player): The player character
        diagnostic_tool (DiagnosticTool): Tool object (for reference)
        energy_crystal (EnergyCrystal): Crystal object (for reference)
    """
    
    def __init__(self):
        """
        Initialize game controller and set up the complete game world.
        """
        # Initialize object references
        self.maintenance_tunnels = None
        self.docking_bay = None
        self.droid = None
        self.player = None
        self.diagnostic_tool = None
        self.energy_crystal = None
        self.last_command = ""
        
        # Set up game world immediately
        self.setup_world()
    
    def setup_world(self):
        """
        Create and configure all game objects according to specifications.
        Sets up the exact Golden Path scenario.
        """
        # Create locations with thematic descriptions
        self.maintenance_tunnels = Location(
            "Maintenance Tunnels",
            "Dark, cramped tunnels filled with pipes and cables. The air hums with mechanical sounds."
        )
        
        self.docking_bay = Location(
            "Docking Bay",
            "A vast chamber with massive bay doors. Ships and cargo containers are scattered about."
        )
        
        # Create bidirectional exits as per specification
        self.maintenance_tunnels.add_exit("east", self.docking_bay)
        self.docking_bay.add_exit("west", self.maintenance_tunnels)
        
        # Set initial game state exactly as specified
        self.maintenance_tunnels.has_tool = True      # Tool in starting location
        self.maintenance_tunnels.droid_present = True # Droid blocks initially  
        self.docking_bay.has_crystal = True           # Crystal in goal location
        
        # Create game objects (composition)
        self.droid = DamagedMaintenanceDroid()
        self.diagnostic_tool = DiagnosticTool()
        self.energy_crystal = EnergyCrystal()
        
        # Create player starting in maintenance tunnels
        self.player = Player(self.maintenance_tunnels)
    
    def start_game(self):
        """
        Main game loop handling user interaction.
        Continues until win condition is met.
        """
        print("=" * 60)
        print("WELCOME TO THE SPACE STATION MAINTENANCE MISSION")
        print("=" * 60)
        print("Your mission: Collect the energy crystal from the docking bay.")
        print("The maintenance droid is malfunctioning and blocking access.")
        print("Use your diagnostic tool to repair it first!")
        print("Type 'help' for available commands.")
        print("=" * 60)
        
        # Main game loop
        while True:
            # Display current location state
            print(self.player.current_location.describe())
            
            # Get user input
            command = input("\n> ").strip().lower()
            self.last_command = command
            
            # Process command
            self.process_input(command)
            
            # Check win condition
            if self.check_win_condition():
                break
    
    def process_input(self, command):
        """
        Parse and execute player commands.
        Implements exact command set as per specification.
        Case-insensitive command handling.
        
        Args:
            command (str): Player input command
        """
        parts = command.split()
        
        if not parts:
            print("Please enter a command.")
            return
        
        # Process commands exactly as specified
        if command.startswith("move ") and len(parts) >= 2:
            direction = parts[1]
            success, message = self.player.move(direction)
            print(message)
        
        elif command == "pick up tool":
            success, message = self.player.pick_up_tool()
            print(message)
        
        elif command == "use tool":
            success, message = self.player.use_tool_on_droid()
            print(message)
        
        elif command == "pick up crystal":
            success, message = self.player.pick_up_crystal()
            print(message)
        
        elif command == "status":
            print(self.player.get_status())
        
        elif command == "win":
            # Win processing happens in check_win_condition()
            pass
        
        elif command == "help":
            self.show_help()
        
        else:
            print("Invalid command. Type 'help' for available commands.")
    
    def show_help(self):
        """
        Display available commands for player guidance.
        """
        print("\nAvailable Commands:")
        print("- move <direction>  : Move in a direction (east, west)")
        print("- pick up tool      : Pick up the diagnostic tool")
        print("- use tool          : Use diagnostic tool on the droid")
        print("- pick up crystal   : Pick up the energy crystal")
        print("- status            : Show current score and hazards")
        print("- win               : Complete the mission (from docking bay)")
        print("- help              : Show this help message")
    
    def check_win_condition(self):
        """
        Check if player has met all win conditions.
        Awards final 30-point bonus and ends game.
        
        Win conditions (ALL required):
        1. Player must be in Docking Bay
        2. Player must have the energy crystal
        3. Player's last command must be "win"
        
        Returns:
            bool: True if game should end (win achieved), False to continue
        """
        if (self.player.current_location == self.docking_bay and 
            self.player.has_crystal and 
            self.last_command == "win"):
            
            # Award final mission completion bonus
            self.player.score += 30
            
            # Display victory screen with final statistics
            print("\n" + "=" * 60)
            print("MISSION COMPLETE!")
            print("=" * 60)
            print("Congratulations! You have successfully retrieved the energy crystal")
            print("and completed your maintenance mission aboard the space station.")
            print(f"Final Score: {self.player.score}")
            print(f"Total Hazards: {self.player.hazard_count}")
            
            # Verify Golden Path scoring
            if self.player.score == 110 and self.player.hazard_count == 0:
                print("PERFECT EXECUTION! Golden Path completed flawlessly!")
            elif self.player.score == 110:
                print("Mission completed with some hazards encountered.")
            
            print("=" * 60)
            return True
        
        return False


# Program entry point
if __name__ == "__main__":
    # Create game controller and start the game
    game = GameController()
    game.start_game()


    direction = direction.lower()