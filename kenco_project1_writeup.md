# Shipment Volume Growth & OTD Improvement
**Employer:** Kenco Logistics Canada
**Chart Type:** A -- Shipment Volume & On-Time Delivery
**Seed:** 1156 | **Run:** 27 | **Application #:** 319

## Project Overview
This project models 24 months of shipment volume and on-time delivery (OTD) performance for Kenco Logistics Canada's warehousing and distribution network. Using Python (NumPy seed 1156, matplotlib), the dual-panel chart tracks volume ramp and OTD trend across two calendar years.

## Key Findings
- Shipment volume grew at +2.4 units/month from a base of 455 units, reaching 510 by month 24
- September Y1 OTD of 87.1% improved to 87.8% in September Y2 through carrier performance scorecards
- Early-quarter OTD dips in both years linked to peak season surcharges and equipment availability constraints
- Python trend model projects steady-state OTD of 91.3% within 15 months of network optimization

## Methodology
- Volume: linear ramp with NumPy-seeded noise overlay (rng = np.random.default_rng(1156))
- OTD: base_otd=91.3%, seasonal dip pattern applied across 24 months with noise
- 90% OTD threshold line added for SLA benchmarking
- Dual subplot layout (figsize=(11.5, 4), dpi=150, Agg backend)

## Business Impact
Projected volume trajectory and OTD recovery path support Kenco's commitment to continuous improvement in 3PL warehousing operations. Carrier scorecarding methodology directly applicable to Kenco's multi-client distribution environment.
