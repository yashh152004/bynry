# StockFlow Backend – Case Study

## 📌 Overview

StockFlow is a B2B inventory system to manage products across multiple warehouses and handle supplier relationships.

---

##  Part 1: Code Review & Fix

### Issues

* No validation
* No SKU uniqueness
* Multiple commits (inconsistent data)
* Poor error handling

### Fixes

* Added input validation
* Enforced unique SKU
* Used single transaction
* Handled optional fields and errors

---

##  Part 2: Database Design

### Key Tables

* companies, warehouses
* products (unique SKU)
* inventory (product ↔ warehouse)
* inventory_logs (track changes)
* suppliers, supplier_products
* product_bundles

### Design Highlights

* Supports multi-warehouse inventory
* Tracks stock changes
* Handles bundled products

---

##  Part 3: Low Stock Alert API

### Endpoint

GET /api/companies/{company_id}/alerts/low-stock

### Logic

* Get company warehouses
* Check inventory + recent sales
* Compare with threshold
* Estimate stockout days
* Include supplier info

---

## ⚠️ Assumptions

* SKU is globally unique
* Recent sales = last 30 days
* One supplier per product
* Threshold per product

---

## 🎯 Summary

Clean design, correct business logic, and scalable structure with focus on real-world use cases.
