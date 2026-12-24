import time
import logging
import numpy as np
import PowerDistributionHub
import DrivetrainController
import system as sys #i fucking hate this

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class BatteryTestAuto:
    
    def __init__(self, power_distro_hub, drivetrain_controller):
        self.power_distro_hub = power_distro_hub
        self.drivetrain_controller = drivetrain_controller
        self.test_duration = 25
        
    def run_battery_test(self):

        logger.info("Starting battery test routine...")
        
        self.drivetrain_controller.set_power(0.5)
        
        logger.info("Drivetrain set to 50% power")
        
        start_time = time.time()
        
        voltage_data = []
        current_data = []
        timestamp_data = []
        
        while time.time() - start_time < self.test_duration:
            voltage, current = self.power_distro_hub.read_battery_data()
            
            voltage_data.append(voltage)
            current_data.append(current)
            timestamp_data.append(time.time())
            
            logger.info(f"Time: {time.time() - start_time:.2f}s, Voltage: {voltage:.3f}V, Current: {current:.3f}A")
            
            time.sleep(0.5)
        
        avg_voltage = np.mean(voltage_data)
        avg_current = np.mean(current_data)
        
        if avg_current > 0:
            effective_resistance = (self.get_resting_voltage() - avg_voltage) / avg_current
            logger.info(f"Effective resistance of battery: {effective_resistance:.4f} ohms")
        else:
            logger.info("Could not calculate effective resistance: current is zero")
            effective_resistance = 0
        
        min_voltage = min(voltage_data)
        max_voltage = max(voltage_data)
        voltage_range = max_voltage - min_voltage
        

        if voltage_range > 0.5:
            logger.warning(f"Warning: Significant voltage difference detected! Min voltage: {min_voltage:.3f}V, Max voltage: {max_voltage:.3f}V, Range: {voltage_range:.3f}V")
            
            logger.info(f"Minimum voltage observed: {min_voltage:.3f}V")
        else:
            logger.info(f"All batteries are within acceptable voltage range. Min voltage: {min_voltage:.3f}V")
        
        return {
            "test_duration": self.test_duration,
            "voltage_data": voltage_data,
            "current_data": current_data,
            "effective_resistance": effective_resistance,
            "min_voltage": min_voltage,
            "voltage_range": voltage_range
        }
    
    def get_resting_voltage(self):
        return 12.6


power_distro_hub = PowerDistributionHub()
drivetrain_controller = DrivetrainController()
test_results = BatteryTestAuto(power_distro_hub, drivetrain_controller).run_battery_test()

print(f"Test duration: {test_results['test_duration']} seconds")
print(f"Average voltage: {test_results['voltage_data']}")
print(f"Average current: {test_results['current_data']}")
print(f"Effective resistance: {test_results['effective_resistance']:.4f} ohms")
print(f"Minimum voltage: {test_results['min_voltage']:.3f}V")
print(f"Voltage range: {test_results['voltage_range']:.3f}V")

power_distro_hub = PowerDistributionHub()
drivetrain_controller = DrivetrainController()

test_results = BatteryTestAuto(power_distro_hub, drivetrain_controller).run_battery_test()

print(f"Test duration: {test_results['test_duration']} seconds")
print(f"Average voltage: {test_results['voltage_data']}")
print(f"Average current: {test_results['current_data']}")
print(f"Effective resistance: {test_results['effective_resistance']:.4f} ohms")
print(f"Minimum voltage: {test_results['min_voltage']:.3f}V")
print(f"Voltage range: {test_results['voltage_range']:.3f}V")