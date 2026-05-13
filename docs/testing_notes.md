# Rail Safety Platform - API Testing Notes

## Environment
- Flask backend running locally on Debian Linux VM
- PostgreSQL database connected successfully
- Python 3.13 virtual environment active

---

# Endpoint Tests

## 1. GET /incidents

### Purpose
Retrieve all incident records from database.

### Test Method
Browser and curl request.

### Expected Result
Return JSON list of incidents.

### Actual Result
Endpoint returned valid JSON successfully.

### Status
PASS

---

## 2. POST /incidents

### Purpose
Insert new incident into PostgreSQL database.

### Test Method
curl POST request using JSON payload.

### Expected Result
Incident stored successfully.

### Actual Result
Database record created and returned success message.

### Status
PASS

---

## 3. POST /annotations

### Purpose
Add annotation linked to incident record.

### Test Method
curl POST request.

### Expected Result
Annotation stored and associated with incident ID.

### Actual Result
Annotation inserted successfully.

### Status
PASS

---

## 4. GET /search?q=

### Purpose
Search incident titles using query parameter.

### Test Method
Browser query and curl request.

### Expected Result
Return matching incident records.

### Actual Result
Matching records returned successfully.

### Status
PASS

---

## 5. GET /filter/location

### Purpose
Filter incidents by location.

### Test Method
Browser query using location parameter.

### Expected Result
Return incidents matching specified location.

### Actual Result
Correct filtered results returned.

### Status
PASS

## 6. Frontend Interface Tests

### Incident Submission Form
Result: PASS

### Search Bar
Result: PASS

### Dynamic Results Display
Result: PASS

### Flask Frontend Rendering
Result: PASS
