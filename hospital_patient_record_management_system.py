"""
HOSPITAL PATIENT RECORD MANAGEMENT SYSTEM
Developed by:
Name: Akansh Pandey
Roll No: 2401830006
Course: BSc(H) Cyber Security
"""

class PatientRecord:
    def __init__(self, patient_id, name, admission_date, treatment_details):
        self.patient_id = patient_id
        self.name = name
        self.admission_date = admission_date
        self.treatment_details = treatment_details
        self.next = None

class PatientLinkedList:
    def __init__(self):
        self.head = None
    
    def insertPatient(self, patient_data):
        """Insert a new patient record into the linked list"""
        new_patient = PatientRecord(
            patient_data['patient_id'],
            patient_data['name'],
            patient_data['admission_date'],
            patient_data['treatment_details']
        )
        
        if not self.head:
            self.head = new_patient
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_patient
        return True
    
    def deletePatient(self, patient_id):
        """Remove a patient record based on PatientID"""
        if not self.head:
            return False
        
        if self.head.patient_id == patient_id:
            self.head = self.head.next
            return True
        
        current = self.head
        while current.next:
            if current.next.patient_id == patient_id:
                current.next = current.next.next
                return True
            current = current.next
        
        return False
    
    def retrievePatient(self, patient_id):
        """Retrieve patient details for a given PatientID"""
        current = self.head
        while current:
            if current.patient_id == patient_id:
                return {
                    'patient_id': current.patient_id,
                    'name': current.name,
                    'admission_date': current.admission_date,
                    'treatment_details': current.treatment_details
                }
            current = current.next
        return None
    
    def displayAllPatients(self):
        """Display all patients in the linked list"""
        patients = []
        current = self.head
        while current:
            patients.append({
                'patient_id': current.patient_id,
                'name': current.name,
                'admission_date': current.admission_date,
                'treatment_details': current.treatment_details
            })
            current = current.next
        return patients

class UndoStack:
    def __init__(self, capacity=100):
        self.capacity = capacity
        self.stack = []
    
    def push(self, action_type, patient_data):
        """Push an action to the stack"""
        if len(self.stack) >= self.capacity:
            self.stack.pop(0)
        self.stack.append({
            'action_type': action_type,
            'patient_data': patient_data
        })
    
    def pop(self):
        """Pop the most recent action from the stack"""
        if not self.stack:
            return None
        return self.stack.pop()
    
    def is_empty(self):
        return len(self.stack) == 0

class EmergencyPatient:
    def __init__(self, patient_id, name, priority_level):
        self.patient_id = patient_id
        self.name = name
        self.priority_level = priority_level

class CircularEmergencyQueue:
    def __init__(self, capacity=5):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1
    
    def is_empty(self):
        return self.front == -1
    
    def is_full(self):
        return (self.rear + 1) % self.capacity == self.front
    
    def enqueue(self, patient):
        if self.is_full():
            return False
        
        if self.is_empty():
            self.front = 0
            self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.capacity
        
        self.queue[self.rear] = patient
        return True
    
    def dequeue(self):
        if self.is_empty():
            return None
        
        patient = self.queue[self.front]
        
        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity
        
        return patient
    
    def display_queue(self):
        if self.is_empty():
            return []
        
        patients = []
        i = self.front
        while True:
            patients.append(self.queue[i])
            if i == self.rear:
                break
            i = (i + 1) % self.capacity
        return patients

class PriorityEmergencyQueue:
    def __init__(self):
        self.high_priority = []
        self.medium_priority = []
        self.low_priority = []
    
    def enqueue(self, patient):
        if patient.priority_level == 1:
            self.high_priority.append(patient)
        elif patient.priority_level == 2:
            self.medium_priority.append(patient)
        else:
            self.low_priority.append(patient)
        return True
    
    def dequeue(self):
        if self.high_priority:
            return self.high_priority.pop(0)
        elif self.medium_priority:
            return self.medium_priority.pop(0)
        elif self.low_priority:
            return self.low_priority.pop(0)
        return None
    
    def display_queue(self):
        all_patients = []
        all_patients.extend(self.high_priority)
        all_patients.extend(self.medium_priority)
        all_patients.extend(self.low_priority)
        return all_patients

class BillingCalculator:
    def __init__(self):
        self.treatment_polynomials = {
            'general': [100, 50, 25, 75],
            'surgery': [500, 200, 100, 300],
            'emergency': [300, 100, 50, 150],
            'consultation': [50, 30, 10, 20]
        }
    
    def evaluate_polynomial(self, coefficients, x):
        result = 0
        for i, coeff in enumerate(coefficients):
            result += coeff * (x ** i)
        return result
    
    def add_polynomials(self, poly1, poly2):
        max_len = max(len(poly1), len(poly2))
        result = [0] * max_len
        
        for i in range(len(poly1)):
            result[i] += poly1[i]
        
        for i in range(len(poly2)):
            result[i] += poly2[i]
        
        return result
    
    def calculateBilling(self, treatment_type, duration_hours, additional_services=0):
        if treatment_type not in self.treatment_polynomials:
            return 0
        
        base_poly = self.treatment_polynomials[treatment_type]
        base_cost = self.evaluate_polynomial(base_poly, duration_hours)
        
        services_poly = [0, 25, 10]
        services_cost = self.evaluate_polynomial(services_poly, additional_services)
        
        return base_cost + services_cost

class InventoryCalculator:
    def __init__(self):
        self.operators = {'+', '-', '*', '/'}
        self.inventory_items = {
            'medA': 10, 'medB': 15, 'eqpA': 100, 
            'eqpB': 150, 'supA': 5, 'supB': 8
        }
    
    def is_operand(self, token):
        return token not in self.operators and token not in ['(', ')']
    
    def evaluate_postfix(self, expression):
        stack = []
        tokens = expression.split()
        
        for token in tokens:
            if self.is_operand(token):
                if token in self.inventory_items:
                    stack.append(self.inventory_items[token])
                else:
                    try:
                        stack.append(float(token))
                    except ValueError:
                        raise ValueError(f"Invalid token: {token}")
            else:
                if len(stack) < 2:
                    raise ValueError("Invalid postfix expression")
                
                b = stack.pop()
                a = stack.pop()
                
                if token == '+':
                    stack.append(a + b)
                elif token == '-':
                    stack.append(a - b)
                elif token == '*':
                    stack.append(a * b)
                elif token == '/':
                    if b == 0:
                        raise ValueError("Division by zero")
                    stack.append(a / b)
        
        if len(stack) != 1:
            raise ValueError("Invalid postfix expression")
        
        return stack[0]
    
    def evaluateInventory(self, inventory_expression):
        try:
            return self.evaluate_postfix(inventory_expression)
        except Exception as e:
            return f"Error: {str(e)}"

class HospitalManagementSystem:
    def __init__(self):
        self.patient_list = PatientLinkedList()
        self.undo_stack = UndoStack()
        self.circular_emergency_queue = CircularEmergencyQueue()
        self.priority_emergency_queue = PriorityEmergencyQueue()
        self.billing_calculator = BillingCalculator()
        self.inventory_calculator = InventoryCalculator()
        self.next_patient_id = 1
    
    def displayDeveloperInfo(self):
        """Display developer information"""
        print("\n" + "="*60)
        print("🏥 HOSPITAL PATIENT RECORD MANAGEMENT SYSTEM")
        print("="*60)
        print("DEVELOPER INFORMATION:")
        print("  Name: Akansh Pandey")
        print("  Roll No: 2401830006")
        print("  Course: BSc(H) Cyber Security")
        print("="*60)
    
    def addPatientRecord(self, patient_data=None):
        """Add a new patient record to the linked list and update undo stack"""
        try:
            if patient_data is None:
                name = input("Enter patient name: ")
                admission_date = input("Enter admission date (DD/MM/YYYY): ")
                treatment_details = input("Enter treatment details: ")
                
                patient_data = {
                    'patient_id': self.next_patient_id,
                    'name': name,
                    'admission_date': admission_date,
                    'treatment_details': treatment_details
                }
            
            success = self.patient_list.insertPatient(patient_data)
            
            if success:
                self.undo_stack.push('add', patient_data.copy())
                if patient_data['patient_id'] >= self.next_patient_id:
                    self.next_patient_id = patient_data['patient_id'] + 1
                print(f"✓ Patient '{patient_data['name']}' added successfully (ID: {patient_data['patient_id']})")
                return True
            else:
                print("✗ Failed to add patient")
                return False
                
        except Exception as e:
            print(f"✗ Error adding patient: {str(e)}")
            return False
    
    def undoAdmission(self):
        """Revert the most recent admission change using the stack"""
        if self.undo_stack.is_empty():
            print("ℹ No actions to undo")
            return
        
        last_action = self.undo_stack.pop()
        
        if last_action['action_type'] == 'add':
            patient_id = last_action['patient_data']['patient_id']
            if self.patient_list.deletePatient(patient_id):
                print(f"↶ Undo: Removed patient '{last_action['patient_data']['name']}'")
            else:
                print("✗ Failed to undo admission")
    
    def manageEmergencyQueue(self, use_priority=True):
        """Enqueue and dequeue patients in emergency queue"""
        while True:
            print("\n" + "="*50)
            print("🚑 EMERGENCY QUEUE MANAGEMENT")
            print("="*50)
            print("1. Add patient to emergency queue")
            print("2. Process next emergency patient")
            print("3. View emergency queue")
            print("4. Switch queue type")
            print("5. Back to main menu")
            
            choice = input("Enter your choice (1-5): ")
            
            if choice == '1':
                self._add_emergency_patient(use_priority)
            elif choice == '2':
                self._process_emergency_patient(use_priority)
            elif choice == '3':
                self._view_emergency_queue(use_priority)
            elif choice == '4':
                use_priority = not use_priority
                queue_type = "PRIORITY" if use_priority else "CIRCULAR"
                print(f"🔄 Switched to {queue_type} queue")
            elif choice == '5':
                break
            else:
                print("✗ Invalid choice")
    
    def _add_emergency_patient(self, use_priority):
        name = input("Enter patient name: ")
        if use_priority:
            print("Priority levels: 🚨 1 (High) | ⚠️  2 (Medium) | ✅ 3 (Low)")
            try:
                priority = int(input("Enter priority level (1-3): "))
                if priority not in [1, 2, 3]:
                    print("✗ Invalid priority level. Using Medium priority.")
                    priority = 2
            except:
                print("✗ Invalid input. Using Medium priority.")
                priority = 2
            patient = EmergencyPatient(self.next_patient_id, name, priority)
            success = self.priority_emergency_queue.enqueue(patient)
        else:
            patient = EmergencyPatient(self.next_patient_id, name, 2)
            success = self.circular_emergency_queue.enqueue(patient)
        
        if success:
            self.next_patient_id += 1
            print(f"✓ Patient '{name}' added to emergency queue")
        else:
            print("✗ Emergency queue is full!")
    
    def _process_emergency_patient(self, use_priority):
        if use_priority:
            patient = self.priority_emergency_queue.dequeue()
        else:
            patient = self.circular_emergency_queue.dequeue()
        
        if patient:
            priority_icons = {1: "🚨", 2: "⚠️", 3: "✅"}
            icon = priority_icons.get(patient.priority_level, "⚕️")
            print(f"{icon} Processing emergency patient: {patient.name} (ID: {patient.patient_id})")
        else:
            print("ℹ No patients in emergency queue")
    
    def _view_emergency_queue(self, use_priority):
        if use_priority:
            patients = self.priority_emergency_queue.display_queue()
            queue_type = "PRIORITY"
        else:
            patients = self.circular_emergency_queue.display_queue()
            queue_type = "CIRCULAR"
        
        if not patients:
            print(f"ℹ {queue_type} emergency queue is empty")
        else:
            print(f"\n📋 {queue_type} Emergency Queue ({len(patients)} patients):")
            for i, patient in enumerate(patients, 1):
                if use_priority:
                    priority_text = {1: "High 🚨", 2: "Medium ⚠️", 3: "Low ✅"}
                    print(f"  {i}. {patient.name} (ID: {patient.patient_id}) - {priority_text[patient.priority_level]}")
                else:
                    print(f"  {i}. {patient.name} (ID: {patient.patient_id})")
    
    def calculateBilling(self):
        """Perform polynomial operations to compute billing"""
        print("\n" + "="*50)
        print("💰 BILLING CALCULATION")
        print("="*50)
        print("Available treatment types: general, surgery, emergency, consultation")
        
        treatment_type = input("Enter treatment type: ").lower()
        if treatment_type not in ['general', 'surgery', 'emergency', 'consultation']:
            print("✗ Invalid treatment type")
            return
        
        try:
            duration = float(input("Enter treatment duration (hours): "))
            additional_services = int(input("Enter number of additional services: "))
        except:
            print("✗ Invalid input")
            return
        
        bill_amount = self.billing_calculator.calculateBilling(
            treatment_type, duration, additional_services
        )
        
        print(f"\n💵 BILL SUMMARY:")
        print(f"  Treatment Type: {treatment_type.upper()}")
        print(f"  Duration: {duration} hours")
        print(f"  Additional Services: {additional_services}")
        print(f"  Total Amount: ${bill_amount:.2f}")
        
        return bill_amount
    
    def evaluateInventory(self):
        """Use postfix expression evaluation for hospital inventory"""
        print("\n" + "="*50)
        print("📦 INVENTORY CALCULATION")
        print("="*50)
        print("Available items: medA($10), medB($15), eqpA($100), eqpB($150), supA($5), supB($8)")
        print("\n📝 Examples:")
        print("  'medA 2 * medB 3 * +' = 2 medA + 3 medB")
        print("  'eqpA 1 * supA 10 * +' = 1 eqpA + 10 supA")
        
        expression = input("\nEnter postfix expression: ")
        
        result = self.inventory_calculator.evaluateInventory(expression)
        
        if isinstance(result, str):
            print(f"✗ {result}")
        else:
            print(f"✓ Total Inventory Cost: ${result:.2f}")
        return result
    
    def demonstrateAllFeatures(self):
        """Demonstrate ALL functions working together"""
        print("\n" + "="*60)
        print("🏥 HOSPITAL SYSTEM - COMPLETE DEMONSTRATION")
        print("="*60)
        
        # 1. DEMONSTRATE LINKED LIST PATIENT MANAGEMENT
        print("\n1. 🔗 LINKED LIST PATIENT MANAGEMENT")
        print("-" * 40)
        
        # Add sample patients
        sample_patients = [
            {'patient_id': 1, 'name': 'John Doe', 'admission_date': '15/01/2024', 'treatment_details': 'General checkup'},
            {'patient_id': 2, 'name': 'Jane Smith', 'admission_date': '16/01/2024', 'treatment_details': 'Heart surgery'},
            {'patient_id': 3, 'name': 'Bob Johnson', 'admission_date': '17/01/2024', 'treatment_details': 'Emergency care'}
        ]
        
        for patient in sample_patients:
            self.addPatientRecord(patient)
        
        # Display all patients
        print("\n📋 All Patients in Linked List:")
        patients = self.patient_list.displayAllPatients()
        for patient in patients:
            print(f"  ID: {patient['patient_id']}, Name: {patient['name']}, Admission: {patient['admission_date']}")
        
        # Retrieve a specific patient
        print(f"\n🔍 Retrieve Patient ID 2:")
        patient = self.patient_list.retrievePatient(2)
        if patient:
            print(f"  Found: {patient['name']} - {patient['treatment_details']}")
        
        # 2. DEMONSTRATE UNDO FUNCTIONALITY
        print("\n2. ↩️ UNDO STACK DEMONSTRATION")
        print("-" * 40)
        print("Adding a test patient to demonstrate undo...")
        test_patient = {'patient_id': 99, 'name': 'Test Patient', 'admission_date': '18/01/2024', 'treatment_details': 'Test'}
        self.patient_list.insertPatient(test_patient)
        self.undo_stack.push('add', test_patient)
        print("✓ Test patient added")
        
        print("Executing undo...")
        self.undoAdmission()
        
        # 3. DEMONSTRATE EMERGENCY QUEUES
        print("\n3. 🚑 EMERGENCY QUEUE DEMONSTRATION")
        print("-" * 40)
        
        # Add emergency patients to both queues
        emergency_patients = [
            EmergencyPatient(101, 'Critical Patient', 1),
            EmergencyPatient(102, 'Urgent Patient', 2),
            EmergencyPatient(103, 'Stable Patient', 3),
            EmergencyPatient(104, 'Very Critical', 1)
        ]
        
        for patient in emergency_patients:
            self.priority_emergency_queue.enqueue(patient)
            self.circular_emergency_queue.enqueue(patient)
        
        print("Priority Queue:")
        self._view_emergency_queue(True)
        
        print("\nCircular Queue:")
        self._view_emergency_queue(False)
        
        print("\nProcessing from Priority Queue:")
        self._process_emergency_patient(True)
        
        # 4. DEMONSTRATE POLYNOMIAL BILLING
        print("\n4. 💰 POLYNOMIAL BILLING CALCULATION")
        print("-" * 40)
        
        test_cases = [
            ('general', 2, 1),
            ('surgery', 5, 3),
            ('emergency', 3, 2)
        ]
        
        for treatment, duration, services in test_cases:
            cost = self.billing_calculator.calculateBilling(treatment, duration, services)
            print(f"  {treatment.upper()}: {duration}hrs + {services} services = ${cost:.2f}")
        
        # 5. DEMONSTRATE POSTFIX INVENTORY
        print("\n5. 📦 POSTFIX INVENTORY CALCULATION")
        print("-" * 40)
        
        test_expressions = [
            "medA 5 * medB 3 * +",  # 5*medA + 3*medB
            "eqpA 2 * supA 10 * +", # 2*eqpA + 10*supA
            "medA 10 * medB 5 * + eqpA 1 * +" # 10*medA + 5*medB + 1*eqpA
        ]
        
        for expr in test_expressions:
            result = self.inventory_calculator.evaluateInventory(expr)
            if not isinstance(result, str):
                print(f"  '{expr}' = ${result:.2f}")
        
        print("\n" + "="*60)
        print("🎉 DEMONSTRATION COMPLETED SUCCESSFULLY!")
        print("="*60)
    
    def run(self):
        """Main program loop"""
        # Display developer information at start
        self.displayDeveloperInfo()
        
        # First demonstrate all features
        self.demonstrateAllFeatures()
        
        # Then run interactive system
        while True:
            print("\n" + "="*50)
            print("🏥 HOSPITAL MANAGEMENT SYSTEM - MAIN MENU")
            print("="*50)
            print("1. Add Patient Record")
            print("2. Delete Patient Record")
            print("3. Retrieve Patient Record")
            print("4. View All Patients")
            print("5. Undo Last Admission")
            print("6. Manage Emergency Queue")
            print("7. Calculate Patient Billing")
            print("8. Evaluate Inventory Requirements")
            print("9. Demo All Features")
            print("10. Show Developer Info")
            print("11. Exit")
            
            choice = input("\nEnter your choice (1-11): ")
            
            if choice == '1':
                self.addPatientRecord()
            elif choice == '2':
                try:
                    patient_id = int(input("Enter patient ID to delete: "))
                    if self.patient_list.deletePatient(patient_id):
                        print("✓ Patient deleted successfully")
                    else:
                        print("✗ Patient not found")
                except:
                    print("✗ Invalid patient ID")
            elif choice == '3':
                try:
                    patient_id = int(input("Enter patient ID to retrieve: "))
                    patient = self.patient_list.retrievePatient(patient_id)
                    if patient:
                        print(f"\n📄 Patient Details:")
                        print(f"  ID: {patient['patient_id']}")
                        print(f"  Name: {patient['name']}")
                        print(f"  Admission: {patient['admission_date']}")
                        print(f"  Treatment: {patient['treatment_details']}")
                    else:
                        print("✗ Patient not found")
                except:
                    print("✗ Invalid patient ID")
            elif choice == '4':
                patients = self.patient_list.displayAllPatients()
                if patients:
                    print(f"\n📋 All Patients ({len(patients)} total):")
                    for patient in patients:
                        print(f"  ID: {patient['patient_id']}, Name: {patient['name']}, Admission: {patient['admission_date']}")
                else:
                    print("ℹ No patients in records")
            elif choice == '5':
                self.undoAdmission()
            elif choice == '6':
                use_priority = input("Use priority queue? (y/n): ").lower() == 'y'
                self.manageEmergencyQueue(use_priority)
            elif choice == '7':
                self.calculateBilling()
            elif choice == '8':
                self.evaluateInventory()
            elif choice == '9':
                self.demonstrateAllFeatures()
            elif choice == '10':
                self.displayDeveloperInfo()
            elif choice == '11':
                print("👋 Thank you for using Hospital Management System!")
                print("Developed by: Akansh Pandey | Roll No: 2401830006 | BSc(H) Cyber Security")
                break
            else:
                print("✗ Invalid choice. Please try again.")

# Run the complete system
if __name__ == "__main__":
    print("Initializing Hospital Patient Record Management System...")
    hospital_system = HospitalManagementSystem()
    hospital_system.run()