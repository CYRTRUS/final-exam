# SKE Final Exam, Semester 1 (2025)
# OOP simple delivery service
## Project Overview
This project is about a delivery service which is coded in OOP style. It has a place order feature, delivery feature, show status (summary) feature.
## How To Run
Download the main.py file and run the following command in the terminal.
```bash
python main.py
```
## Project Structure
This file contain 4 classes
### Class Person
```Person```: Parent class for person
#### Attribute:
- ```name```: name
#### Method:
- ```introduce```: return introduce string
### Class Customer
```Customer```: Child class from Person class
#### Attribute:
- ```name```: customer's name
- ```address```: customer's address
- ```order_detail```: customer's order
#### Method:
- ```place_order```: customer can order something
### Class Driver
```Driver```: Child class from Person class
#### Attribute:
- ```name```: driver's name
- ```vehicle```: driver's vehicle
#### Method:
- ```deliver```: driver can deliver something
### Class DeliveryOrder
```DeliveryOrder```: Ordering class
#### Attribute:
- ```customer```: customer's name
- ```item```: customer's item
- ```status```: delivery's status
- ```driver```: driver that take this order
#### Method:
- ```assign_driver```: assign the order to the driver
- ```summary```: show the summary of the order (Item, Customer, Status, Driver)
## The Output
```bash
Hi, I'm Alice.
Hi, I'm Bob.
Hi, I'm David.

Order Summary:
Item: Laptop
Customer: Alice
Status: preparing
Driver: David

Order Summary:
Item: Headphones
Customer: Bob
Status: preparing
Driver: David

David is delivering Laptop to Alice using motorcycle.
David is delivering Headphones to Bob using motorcycle.

Final Status:
Order for Laptop → delivered
Order for Headphones → delivered
```
## Conclusion
Everything is complete! No bug at all. (^U^)