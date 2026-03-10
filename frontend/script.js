// ======================= DATA ARRAYS =======================
let patients = [
    { name: "John Smith", age: 45, gender: "Male", email: "john@example.com", phone: "1234567890", disease: "Flu", doctor: "Dr. Alice" }
];
let doctors = [
    { name: "Dr. Alice", specialization: "Cardiologist", email: "alice@example.com", phone: "9876543210" }
];
let appointments = [];
let pharmacy = [];
let billing = [];
let labs = [];
let wards = [
    { name: "Ward A", beds: 20, status: "Available" },
    { name: "Ward B", beds: 10, status: "Occupied" }
];

// ======================= DASHBOARD UPDATE =======================
function updateDashboard() {
    document.getElementById('totalPatients').innerText = patients.length;
    document.getElementById('totalDoctors').innerText = doctors.length;
    document.getElementById('appointmentsToday').innerText = appointments.length;
    let totalBeds = wards.reduce((sum, ward) => sum + parseInt(ward.beds), 0);
    document.getElementById('availableBeds').innerText = totalBeds;
}

// ======================= TABLE RENDER FUNCTIONS =======================
function renderTable(dataArray, tableId, columns) {
    let table = document.getElementById(tableId);
    let html = "<tr>";
    columns.forEach(col => html += `<th>${col.charAt(0).toUpperCase() + col.slice(1)}</th>`);
    html += "<th>Action</th></tr>";

    dataArray.forEach((item, index) => {
        html += "<tr>";
        columns.forEach(col => html += `<td>${item[col]}</td>`);
        html += `<td><button class="delete-btn" onclick="${tableId.replace('Table','')}Delete(${index})">Delete</button></td>`;
        html += "</tr>";
    });
    table.innerHTML = html;
}

// ======================= PATIENT FUNCTIONS =======================
function addPatient() {
    let newPatient = {
        name: document.getElementById('addPatientName').value,
        age: document.getElementById('addPatientAge').value,
        gender: document.getElementById('addPatientGender').value,
        email: document.getElementById('addPatientEmail').value,
        phone: document.getElementById('addPatientPhone').value,
        disease: document.getElementById('addPatientDisease').value,
        doctor: document.getElementById('addPatientDoctor').value
    };
    patients.push(newPatient);
    renderTable(patients, 'patientsTable', ['name','age','gender','email','phone','disease','doctor']);
    updateDashboard();
    clearPatientInputs();
}
function clearPatientInputs() {
    ['addPatientName','addPatientAge','addPatientGender','addPatientEmail','addPatientPhone','addPatientDisease','addPatientDoctor'].forEach(id => document.getElementById(id).value = '');
}
function patientsDelete(index) {
    patients.splice(index,1);
    renderTable(patients, 'patientsTable', ['name','age','gender','email','phone','disease','doctor']);
    updateDashboard();
}

// ======================= DOCTOR FUNCTIONS =======================
function addDoctor() {
    let newDoctor = {
        name: document.getElementById('addDoctorName').value,
        specialization: document.getElementById('addDoctorSpecialization').value,
        email: document.getElementById('addDoctorEmail').value,
        phone: document.getElementById('addDoctorPhone').value
    };
    doctors.push(newDoctor);
    renderTable(doctors, 'doctorsTable', ['name','specialization','email','phone']);
    updateDashboard();
    clearDoctorInputs();
}
function clearDoctorInputs() {
    ['addDoctorName','addDoctorSpecialization','addDoctorEmail','addDoctorPhone'].forEach(id => document.getElementById(id).value = '');
}
function doctorsDelete(index) {
    doctors.splice(index,1);
    renderTable(doctors, 'doctorsTable', ['name','specialization','email','phone']);
    updateDashboard();
}

// ======================= APPOINTMENT FUNCTIONS =======================
function addAppointment() {
    let newAppointment = {
        patient: document.getElementById('addAppointmentPatient').value,
        doctor: document.getElementById('addAppointmentDoctor').value,
        date: document.getElementById('addAppointmentDate').value,
        time: document.getElementById('addAppointmentTime').value,
        status: document.getElementById('addAppointmentStatus').value
    };
    appointments.push(newAppointment);
    renderTable(appointments, 'appointmentsTable', ['patient','doctor','date','time','status']);
    updateDashboard();
    clearAppointmentInputs();
}
function clearAppointmentInputs() {
    ['addAppointmentPatient','addAppointmentDoctor','addAppointmentDate','addAppointmentTime','addAppointmentStatus'].forEach(id => document.getElementById(id).value = '');
}
function appointmentsDelete(index) {
    appointments.splice(index,1);
    renderTable(appointments, 'appointmentsTable', ['patient','doctor','date','time','status']);
    updateDashboard();
}

// ======================= PHARMACY FUNCTIONS =======================
function addMedicine() {
    let newMedicine = {
        name: document.getElementById('addMedicineName').value,
        quantity: document.getElementById('addMedicineQuantity').value,
        price: document.getElementById('addMedicinePrice').value
    };
    pharmacy.push(newMedicine);
    renderTable(pharmacy, 'pharmacyTable', ['name','quantity','price']);
    clearMedicineInputs();
}
function clearMedicineInputs() {
    ['addMedicineName','addMedicineQuantity','addMedicinePrice'].forEach(id => document.getElementById(id).value = '');
}
function pharmacyDelete(index) {
    pharmacy.splice(index,1);
    renderTable(pharmacy, 'pharmacyTable', ['name','quantity','price']);
}

// ======================= BILLING FUNCTIONS =======================
function addBill() {
    let newBill = {
        patient: document.getElementById('addBillPatient').value,
        amount: document.getElementById('addBillAmount').value,
        date: document.getElementById('addBillDate').value
    };
    billing.push(newBill);
    renderTable(billing, 'billingTable', ['patient','amount','date']);
    clearBillInputs();
}
function clearBillInputs() {
    ['addBillPatient','addBillAmount','addBillDate'].forEach(id => document.getElementById(id).value = '');
}
function billingDelete(index) {
    billing.splice(index,1);
    renderTable(billing, 'billingTable', ['patient','amount','date']);
}

// ======================= LAB FUNCTIONS =======================
function addLab() {
    let newLab = {
        patient: document.getElementById('addLabPatient').value,
        test: document.getElementById('addLabTest').value,
        date: document.getElementById('addLabDate').value,
        status: document.getElementById('addLabStatus').value
    };
    labs.push(newLab);
    renderTable(labs, 'labsTable', ['patient','test','date','status']);
    clearLabInputs();
}
function clearLabInputs() {
    ['addLabPatient','addLabTest','addLabDate','addLabStatus'].forEach(id => document.getElementById(id).value = '');
}
function labsDelete(index) {
    labs.splice(index,1);
    renderTable(labs, 'labsTable', ['patient','test','date','status']);
}

// ======================= WARD FUNCTIONS =======================
function addWard() {
    let newWard = {
        name: document.getElementById('addWardName').value,
        beds: document.getElementById('addWardBeds').value,
        status: document.getElementById('addWardStatus').value
    };
    wards.push(newWard);
    renderTable(wards, 'wardsTable', ['name','beds','status']);
    updateDashboard();
    clearWardInputs();
}
function clearWardInputs() {
    ['addWardName','addWardBeds','addWardStatus'].forEach(id => document.getElementById(id).value = '');
}
function wardsDelete(index) {
    wards.splice(index,1);
    renderTable(wards, 'wardsTable', ['name','beds','status']);
    updateDashboard();
}

// ======================= SECTION NAVIGATION =======================
function showSection(sectionId) {
    document.querySelectorAll('section').forEach(sec => sec.style.display = 'none');
    document.getElementById(sectionId).style.display = 'block';
}

// ======================= SEARCH FUNCTION =======================
function searchTable(inputId, dataArray, tableId, columns) {
    let filter = document.getElementById(inputId).value.toLowerCase();
    let filteredData = dataArray.filter(item => 
        Object.values(item).some(val => val.toString().toLowerCase().includes(filter))
    );
    renderTable(filteredData, tableId, columns);
}

// ======================= INITIAL RENDER =======================
updateDashboard();
renderTable(patients, 'patientsTable', ['name','age','gender','email','phone','disease','doctor']);
renderTable(doctors, 'doctorsTable', ['name','specialization','email','phone']);
renderTable(appointments, 'appointmentsTable', ['patient','doctor','date','time','status']);
renderTable(pharmacy, 'pharmacyTable', ['name','quantity','price']);
renderTable(billing, 'billingTable', ['patient','amount','date']);
renderTable(labs, 'labsTable', ['patient','test','date','status']);
renderTable(wards, 'wardsTable', ['name','beds','status']);

// ======================= SEARCH EVENT LISTENERS =======================
document.getElementById('searchPatients').addEventListener('input', () => searchTable('searchPatients', patients, 'patientsTable', ['name','age','gender','email','phone','disease','doctor']));
document.getElementById('searchDoctors').addEventListener('input', () => searchTable('searchDoctors', doctors, 'doctorsTable', ['name','specialization','email','phone']));
document.getElementById('searchAppointments').addEventListener('input', () => searchTable('searchAppointments', appointments, 'appointmentsTable', ['patient','doctor','date','time','status']));
document.getElementById('searchPharmacy').addEventListener('input', () => searchTable('searchPharmacy', pharmacy, 'pharmacyTable', ['name','quantity','price']));
document.getElementById('searchBilling').addEventListener('input', () => searchTable('searchBilling', billing, 'billingTable', ['patient','amount','date']));
document.getElementById('searchLabs').addEventListener('input', () => searchTable('searchLabs', labs, 'labsTable', ['patient','test','date','status']));
document.getElementById('searchWards').addEventListener('input', () => searchTable('searchWards', wards, 'wardsTable', ['name','beds','status']));


