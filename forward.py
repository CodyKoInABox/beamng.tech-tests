from beamngpy import BeamNGpy, Scenario, Vehicle
import time

# Connect to BeamNG.tech
beamng = BeamNGpy('localhost', 64256,
    home='E:\\WorkingFolder\\BeamNG.tech.v0.37.6.0\\BeamNG.tech.v0.37.6.0',
    user='E:\\WorkingFolder\\BeamNG.tech.v0.37.6.0\\User')
beamng.open(launch=True)

scenario = Scenario('smallgrid', 'example_scenario')

vehicle = Vehicle('ego_vehicle', model='etk800', licence='PYTH0N', color='Red')

scenario.add_vehicle(vehicle, pos=(0, 0, 0), rot_quat=(0, 0, 0, 1))

scenario.make(beamng)
beamng.load_scenario(scenario)
beamng.start_scenario()

vehicle.ai_set_mode('disabled')

for _ in range(20):
    vehicle.control(throttle=0.5, steering=0.0)
    sensors = vehicle.state
    print(f"Speed: {sensors['vel'][0]:.2f} m/s | Position: {sensors['pos']}")
    time.sleep(0.2)

beamng.close()