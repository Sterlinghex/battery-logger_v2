from flask import Flask, request, jsonify
import battery_test_auto
import json

app = Flask(__name__)

@app.route('/api/test', methods=['POST'])
def start_battery_test():
    try:
        data = request.get_json()
        power_level = data.get('power_level', 0.5)
        duration = data.get('duration', 25)
        test_type = data.get('test_type', 'wheels-off')
        
        if power_level < 0 or power_level > 1:
            return jsonify({"error": "Power level must be between 0 and 1"}), 400
        if duration < 20 or duration > 30:
            return jsonify({"error": "Duration must be between 20 and 30 seconds"}), 400
        
        results = battery_test_auto.BatteryTestAuto(
            battery_test_auto.power_distro_hub,
            battery_test_auto.drivetrain_controller
        ).run_battery_test(power_level, duration, test_type)
        
        return jsonify({
            "success": True,
            "results": results,
            "message": f"Battery test completed successfully with {duration} seconds duration"
        })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
