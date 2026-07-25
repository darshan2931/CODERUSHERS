"""Generate a sample cybersecurity CV for testing the PWNDORA pipeline."""
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_sample_cv():
    doc = Document()
    
    style = doc.styles['Normal']
    style.font.name = 'Calibri'
    style.font.size = Pt(11)

    name = doc.add_heading('Darshan K', level=0)
    doc.add_paragraph('darshan@example.com | +91-9876543210 | Kochi, India')
    doc.add_paragraph('LinkedIn: linkedin.com/in/darshan | GitHub: github.com/darshan')

    doc.add_heading('Professional Summary', level=1)
    doc.add_paragraph(
        'Cybersecurity enthusiast with 2 years of experience in network security, '
        'vulnerability assessment, and penetration testing. Skilled in Python scripting, '
        'Wireshark analysis, and OWASP methodologies. Holds CompTIA Security+ certification '
        'and actively pursuing CEH certification.'
    )

    doc.add_heading('Technical Skills', level=1)
    doc.add_paragraph('Network Security: Firewall Configuration, IDS/IPS, VPN, TCP/IP')
    doc.add_paragraph('Security Tools: Wireshark, Nmap, Burp Suite, Metasploit, Nessus')
    doc.add_paragraph('Programming: Python, Bash scripting, SQL')
    doc.add_paragraph('Frameworks: OWASP Top 10, NIST, MITRE ATT&CK')
    doc.add_paragraph('Operating Systems: Linux (Kali, Ubuntu), Windows Server')
    doc.add_paragraph('Cloud Security: AWS basics, basic Docker container security')
    doc.add_paragraph('Cryptography: Basic PKI, SSL/TLS, encryption algorithms')

    doc.add_heading('Certifications', level=1)
    doc.add_paragraph('CompTIA Security+ (2024)')
    doc.add_paragraph('AWS Cloud Practitioner (2023)')

    doc.add_heading('Experience', level=1)
    
    doc.add_heading('Security Analyst Intern | CyberTech Solutions', level=2)
    doc.add_paragraph('Jan 2024 - Jun 2024')
    doc.add_paragraph('- Performed vulnerability assessments using Nessus and OpenVAS')
    doc.add_paragraph('- Configured and monitored IDS/IPS systems using Snort')
    doc.add_paragraph('- Conducted network traffic analysis using Wireshark')
    doc.add_paragraph('- Assisted in incident response procedures for phishing attacks')
    doc.add_paragraph('- Wrote Python scripts for automated log analysis')

    doc.add_heading('IT Support Technician | TechServe India', level=2)
    doc.add_paragraph('Jun 2022 - Dec 2023')
    doc.add_paragraph('- Managed firewall rules and access control lists')
    doc.add_paragraph('- Monitored network traffic for security anomalies')
    doc.add_paragraph('- Assisted in security audits and compliance checks')
    doc.add_paragraph('- Maintained documentation for security procedures')

    doc.add_heading('Education', level=1)
    doc.add_paragraph('B.Tech in Computer Science and Engineering')
    doc.add_paragraph('Kerala University, 2022')
    doc.add_paragraph('Relevant coursework: Network Security, Cryptography, Operating Systems')

    doc.add_heading('Projects', level=1)
    doc.add_paragraph('SOC Automation Lab: Built a home SOC using Splunk and Zeek for log analysis and threat detection.')
    doc.add_paragraph('Python Security Toolkit: Developed a collection of Python scripts for port scanning and vulnerability detection.')
    doc.add_paragraph('Wireshark Traffic Analysis: Analyzed PCAP files to identify suspicious network patterns.')

    doc.save('/tmp/sample_cv.docx')
    print("Sample CV created at /tmp/sample_cv.docx")

if __name__ == '__main__':
    create_sample_cv()
