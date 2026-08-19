# 🐍 Object-Oriented Programming Projects in Python

This repository contains a collection of **five mini-projects** demonstrating core concepts of Object-Oriented Programming (OOP) in Python.  
Each project showcases **Inheritance, Polymorphism, Encapsulation, Method Overriding, Abstraction, and super() usage** in practical scenarios.

---

## 📂 Projects Included

### 1. 🎮 Game Character System (Medium)
- Base class: `Character` (attributes: name, health, method: attack)
- Child classes: `Warrior`, `Mage`, `Archer` (override `attack()` differently)
- Demonstrates **Inheritance, Method Overriding, Polymorphism**
- Bonus: Uses `super()` in constructors

---

### 2. 🤖 Smart Home System (Medium/Hard)
- Device classes: `Light`, `Speaker`, `SecurityCamera`
- Each overrides `turn_on()` with unique behavior
- Demonstrates **Encapsulation** (private recording state), **Polymorphism**
- Bonus: `SmartHome` container class with `turn_everything_on()`

---

### 3. 🚀 Space Mission System (Hard)
- Base class: `Spacecraft` (attributes: name, fuel, method: travel)
- Child classes: `CargoShip`, `ResearchShip` (override `travel()`)
- Demonstrates **Inheritance, super(), Method Overriding, Polymorphism**
- Bonus: Encapsulates fuel with private attribute `__fuel` and getter/setter

---

### 4. 🕵️ Secret Agent System (Hard)
- Base class: `Agent` (attributes: name, agent_id, private `__salary`)
- Child classes: `FieldAgent`, `CyberAgent` (override `mission()`)
- Demonstrates **Encapsulation, Inheritance, Polymorphism**
- Bonus: Implements **Abstraction** using `abc.ABC` and abstract method `mission()`

---

### 5. 🏪 Virtual Mall System (Challenge )
- Base class: `Shop` (attributes: shop_name, owner, private `__revenue`)
- Child classes: `ClothingShop`, `FoodShop`, `ElectronicsShop` (override
