# Smart City Simulation

A Python-based smart city simulation project developed to explore Object-Oriented Programming (OOP), system modeling, and simulation logic.

The project aims to gradually build a simplified smart city environment where different components, such as roads, buildings, vehicles, traffic lights, sensors, and emergency services, can be modeled and eventually interact with each other.

This is an educational project designed to practice software design and simulation concepts, rather than a real-world smart city implementation.

## Project Goals

The main objectives of this project are:

- Practice Object-Oriented Programming in Python.
- Improve class design and object relationships.
- Model real-world entities as Python objects.
- Understand how different components interact within a larger system.
- Develop problem-solving and system modeling skills.
- Gradually build a modular and maintainable simulation application.

## Development Roadmap

The project is planned to be developed in **five major versions**. Each version introduces new components and functionality, gradually transforming the initial city model into a more complete simulation system.

### V1 - City Foundation

**Goal:** Build the basic structure of a city.

This version focuses on creating the initial city environment and managing its basic components.

Planned and implemented features:

- Create the `City` class.
- Create basic `Road` objects.
- Create basic `Building` objects.
- Store and manage roads and buildings within a city.
- Establish relationships between buildings and roads.
- Display general city information.
- Display lists of roads and buildings.
- Prevent adding the same object more than once.

**Status:** Completed

### V2 - Traffic System

**Goal:** Introduce basic traffic functionality and interactions between city components.

Planned features:

- Create `Vehicle` objects.
- Introduce `TrafficLights`.
- Connect vehicles to roads.
- Implement basic vehicle movement.
- Implement traffic light states and behavior.
- Model basic interactions between vehicles, roads, and traffic lights.

**Status:** Planned

### V3 - Sensors & Monitoring

**Goal:** Enable the city to collect and monitor basic traffic information.

Planned features:

- Introduce `Sensor` objects.
- Monitor the number of vehicles on roads.
- Detect basic traffic conditions.
- Store monitoring data.
- Implement simple traffic-related responses.

**Status:** Planned

### V4 - Emergency Services & Energy

**Goal:** Introduce more complex city operations and resource management.

Planned features:

- Introduce emergency services such as police, fire departments, and ambulances.
- Simulate basic incidents, including accidents and fires.
- Dispatch emergency vehicles.
- Introduce energy consumption.
- Connect buildings to the energy system.
- Model interactions between emergency services and other city components.

**Status:** Planned

### V5 - Simulation Engine & Visualization

**Goal:** Transform the project into a more complete simulation system.

Planned features:

- Introduce a `SimulationEngine`.
- Simulate the passage of time.
- Execute simulation steps.
- Coordinate different city components.
- Generate reports and statistics.
- Introduce data visualization.
- Improve the overall system architecture.

**Status:** Planned

Advanced features such as route optimization, intelligent traffic management, and data-driven decision-making may be considered after the successful completion of the main development versions.

## Current Project Structure

The initial version uses a simple modular structure:

```text
Smart-City-Simulation/

- main.py
- city.py
- roads.py
- building.py
```

As the project evolves, its structure will be expanded to accommodate additional components and systems.

## Technologies

- **Python**
- Object-Oriented Programming (OOP)
- Python Standard Library

No external libraries are currently required.

## Running the Project

python main.py


## Project Status

The project is currently in **Version 1 — City Foundation**.

The initial city structure has been implemented, including the management of roads and buildings, basic object relationships, and information display methods.

Further development will follow the five-version roadmap described above.

## Learning Approach

This project is being developed incrementally, with an emphasis on understanding the underlying concepts rather than simply implementing features.

Each version builds upon the previous one, allowing the system to grow gradually while maintaining readable, modular, and understandable code.