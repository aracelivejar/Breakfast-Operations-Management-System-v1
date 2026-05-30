# Breakfast Operations Management System (BOMS-v1.0)

## Business Context

A breakfast and cafeteria operation needs a system to:

* Track operational incidents
* Manage inventory
* Monitor stock levels
* Generate PDF and Excel reports
* Support different user roles

The system will be used by chefs, supervisors, and managers.

## User Roles

### Chef

**Permissions**

* View Inventory
* Create Incident
* View Incidents

**Restrictions**

* Can't Delete Incidents
* Can't Generate Reports
* Can't  Manage Inventory

### Supervisor

**Permissions**

* View Inventory
* Update Inventory
* Create Incident
* Update Incident
* Generate Reports

### Manager

**Full Access**

* Inventory Management (CRUD)
* Incident Management (CRUD)
* Reports
* Statistics

## Work Stations

### Breakfast Station

**Products**

* Omelettes
* Salad
* Avocado
* Smoked Butter
* Bread
* Bacon
* Smoked Salmon
* Sunny-side Eggs
* French Toast
* Steak

### Bakery Station

**Products**

* Croissants
* Brownie
* Carrot Cake

### Beverage Station

**Products**

* Coffee Beans
* Milk
* Tea
* Orange Juice
* Hot Chocolate
* Water

## Example Incidents

### Breakfast Station

* Missing Avocado Supply
* Burned French Toast
* Wrong Egg Preparation
* Smoked Salmon Out of Stock

### Bakery Station

* Croissants Out of Stock
* Burned Brownies
* Delayed Product Replenishment

### Beverage Station

* Coffee Machine Failure
* Milk Shortage
* Orange Juice Out of Stock
* Water Dispenser Malfunction

## Incident Priority Levels

### Critical

Operations can't  continue normally.

**Immediate action required**

**Examples**

* Coffee Machine Failure
* No Electricity
* Refrigerator Failure

### High

Service is affected.

**Requires prompt attention**

**Examples**

* Orange Juice Out of Stock
* Missing Milk Delivery
* Croissants Unavailable

### Medium

Minor impact on operations.

**Examples**

* Burned French Toast
* Incorrect Order Preparation

### Low

Cosmetic or minor issues.

**Examples**

* Missing Serving Spoon
* Product Label Missing

## Main System Modules

### Inventory Management

Features:

* Add Product
* View Inventory
* Update Stock
* Delete Product
* Low Stock Alerts

### Incident Management

Features:

* Create Incident
* View Incidents
* Update Incident
* Delete Incident

### Reports

Available Reports:

* Inventory Report PDF
* Inventory Report Excel
* Incident Report PDF
* Incident Report Excel
* Operational Summary Report


## Future Enhancements

* User Authentication
* Dashboard with Statistics
* Automated Testing with Pytest
* SQL Server Integration
* ReportLab Professional Reports
* PDF Reports with Tables
* Report Reports with Images
* Company Branding Integration

