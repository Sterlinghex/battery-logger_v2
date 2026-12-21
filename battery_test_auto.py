import time
import logging
import numpy as np

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class BatteryTestAuto:
    """
    A class to perform battery test auto routines for an FRC robot.
    """
    
    def __init__(self, power_distro_hub, drivetrain_controller):
        """
        Initialize the battery test auto routine.
        
        Args:
            power_distro_hub: Object representing the power distribution hub
            drivetrain_controller: Object representing the drivetrain controller
        """
        self.power_distro_hub = power_distro_hub
        self.drivetrain_controller = drivetrain_controller
        self.test_duration = 25  # seconds (between 20-30 seconds as requested)
        
    def run_battery_test(self):
        """
        Run the battery test auto routine.
        
        This routine:
        1. Controls the drivetrain at fixed power for 20-30 seconds
        2. Logs battery voltage and total current from the power distribution hub
        3. Calculates effective resistance of the battery (including connection and lug resistance)
        4. Logs minimum voltage if one battery dips significantly below others
        """
        
        # Start the test
        logger.info("Starting battery test routine...")
        
        # Set the drivetrain to fixed power (e.g., 50%)
        self.drivetrain_controller.set_power(0.5)
        
        # Log initial values
        logger.info("Drivetrain set to 50% power")
        
        # Start timing
        start_time = time.time()
        
        # Arrays to store data
        voltage_data = []
        current_data = []
        timestamp_data = []
        
        # Run the test for the specified duration
        while time.time() - start_time < self.test_duration:
            # Read battery voltage and current from power distribution hub
            voltage, current = self.power_distro_hub.read_battery_data()
            
            # Store the data
            voltage_data.append(voltage)
            current_data.append(current)
            timestamp_data.append(time.time())
            
            # Log the current reading
            logger.info(f"Time: {time.time() - start_time:.2f}s, Voltage: {voltage:.3f}V, Current: {current:.3f}A")
            
            # Small delay to avoid overwhelming the system
            time.sleep(0.5)
        
        # Calculate effective resistance
        # Using the formula: R = (V_resting - V_loading) / I
        # We'll use the average voltage and current for the test
        avg_voltage = np.mean(voltage_data)
        avg_current = np.mean(current_data)
        
        # Calculate effective resistance
        if avg_current > 0:
            effective_resistance = (self.get_resting_voltage() - avg_voltage) / avg_current
            logger.info(f"Effective resistance of battery: {effective_resistance:.4f} ohms")
        else:
            logger.info("Could not calculate effective resistance: current is zero")
            effective_resistance = 0
        
        # Find minimum voltage and check if any battery dips significantly
        min_voltage = min(voltage_data)
        max_voltage = max(voltage_data)
        voltage_range = max_voltage - min_voltage
        
        # Check if any battery dips significantly
        if voltage_range > 0.5:  # 0.5V threshold for significant difference
            logger.warning(f"Warning: Significant voltage difference detected! Min voltage: {min_voltage:.3f}V, Max voltage: {max_voltage:.3f}V, Range: {voltage_range:.3f}V")
            
            # Log the minimum voltage
            logger.info(f"Minimum voltage observed: {min_voltage:.3f}V")
        else:
            logger.info(f"All batteries are within acceptable voltage range. Min voltage: {min_voltage:.3f}V")
        
        # Return results
        return {
            "test_duration": self.test_duration,
            "voltage_data": voltage_data,
            "current_data": current_data,
            "effective_resistance": effective_resistance,
            "min_voltage": min_voltage,
            "voltage_range": voltage_range
        }
    
    def get_resting_voltage(self):
        """
        Return the resting voltage of the battery.
        
        In practice, this would be the voltage when no load is applied.
        For a real implementation, this would need to be measured with no load.
        """
        # For demonstration purposes, we'll return a placeholder value
        # In a real implementation, this would be measured with no load
        return 12.6  # Example value for a 12V battery

# Create instances of your hardware components
power_distro_hub = PowerDistributionHub()
drivetrain_controller = DrivetrainController()
# Run the battery test
test_results = BatteryTestAuto(power_distro_hub, drivetrain_controller).run_battery_test()

# Print the results
print(f"Test duration: {test_results['test_duration']} seconds")
print(f"Average voltage: {test_results['voltage_data']}")
print(f"Average current: {test_results['current_data']}")
print(f"Effective resistance: {test_results['effective_resistance']:.4f} ohms")
print(f"Minimum voltage: {test_results['min_voltage']:.3f}V")
print(f"Voltage range: {test_results['voltage_range']:.3f}V")

# Create instances of your hardware components
power_distro_hub = PowerDistributionHub()
drivetrain_controller = DrivetrainController()
# Run the battery test
test_results = BatteryTestAuto(power_distro_hub, drivetrain_controller).run_battery_test()

# Print the results
print(f"Test duration: {test_results['test_duration']} seconds")
print(f"Average voltage: {test_results['voltage_data']}")
print(f"Average current: {test_results['current_data']}")
print(f"Effective resistance: {test_results['effective_resistance']:.4f} ohms")
print(f"Minimum voltage: {test_results['min_voltage']:.3f}V")
print(f"Voltage range: {test_results['voltage_range']:.3f}V")
