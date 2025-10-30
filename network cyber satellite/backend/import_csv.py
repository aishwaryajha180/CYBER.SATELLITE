import pandas as pd
from app import db
from models import UrlClassification

df = pd.read_csv('satellite_cybersec_500rows.csv')

for _, row in df.iterrows():
    record = UrlClassification(
        url=row['url'],
        classification=row['classification'],
        confidence=row['confidence'],
        created_at=row['created_at'],
        threat_type=row['threat_type'],
        source_country=row['source_country'],
        satellite_id=row['satellite_id'],
        satellite_type=row['satellite_type'],
        orbit_altitude_km=row['orbit_altitude_km'],
        signal_strength_db=row['signal_strength_db'],
        detected_protocol=row['detected_protocol'],
        packet_size_bytes=row['packet_size_bytes'],
        encrypted=row['encrypted'],
        malware_family=row['malware_family'],
        event_id=row['event_id'],
        source_ip=row['source_ip'],
        dest_ip=row['dest_ip'],
        ground_station_id=row['ground_station_id'],
        is_manual_review=row['is_manual_review'],
        mitigation_status=row['mitigation_status'],
        alert_level=row['alert_level'],
        user_agent=row['user_agent'],
        agent_version=row['agent_version'],
        cve_id=row['cve_id'],
        domain_registrar=row['domain_registrar'],
        domain_age_days=row['domain_age_days'],
        asn_number=row['asn_number'],
        incident_report_url=row['incident_report_url'],
        notes=row['notes'],
        action_taken=row['action_taken']
    )
    db.session.add(record)

db.session.commit()
print("Import completed.")
