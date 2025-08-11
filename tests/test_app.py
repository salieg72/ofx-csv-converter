import os
import sys
import pytest
from app import app as flask_app
import io

# Add the root directory to the python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

@pytest.fixture
def app():
    yield flask_app

@pytest.fixture
def client(app):
    return app.test_client()

def test_index(client):
    """Test the index page."""
    response = client.get('/')
    assert response.status_code == 200
    assert b"OFX to CSV Converter" in response.data

def test_convert_file(client):
    """Test file conversion."""
    # Create a dummy OFX file in memory
    ofx_content = """
OFXHEADER:100
DATA:OFXSGML
VERSION:102
SECURITY:NONE
ENCODING:USASCII
CHARSET:1252
COMPRESSION:NONE
OLDFILEUID:NONE
NEWFILEUID:NONE

<OFX>
 <SIGNONMSGSRSV1>
    <SONRS>
      <STATUS>
        <CODE>0
        <SEVERITY>INFO
      </STATUS>
      <DTSERVER>20230101120000
      <LANGUAGE>ENG
    </SONRS>
 </SIGNONMSGSRSV1>
 <BANKMSGSRSV1>
    <STMTTRNRS>
      <TRNUID>1
      <STATUS>
        <CODE>0
        <SEVERITY>INFO
      </STATUS>
      <STMTRS>
        <CURDEF>USD
        <BANKACCTFROM>
          <BANKID>123456789
          <ACCTID>987654321
          <ACCTTYPE>CHECKING
        </BANKACCTFROM>
        <BANKTRANLIST>
          <DTSTART>20230101000000
          <DTEND>20230131235959
          <STMTTRN>
            <TRNTYPE>DEBIT
            <DTPOSTED>20230115120000
            <TRNAMT>-123.45
            <FITID>12345
            <NAME>Test Transaction
            <MEMO>This is a test
          </STMTTRN>
        </BANKTRANLIST>
        <LEDGERBAL>
          <BALAMT>1000.00
          <DTASOF>20230131235959
        </LEDGERBAL>
      </STMTRS>
    </STMTTRNRS>
 </BANKMSGSRSV1>
</OFX>
"""
    data = {
        'ofx_file': (io.BytesIO(ofx_content.encode('utf-8')), 'test.ofx')
    }

    response = client.post('/convert', data=data, content_type='multipart/form-data')

    assert response.status_code == 200
    assert response.mimetype == 'text/csv'

    # Check the content of the CSV file
    csv_data = response.data.decode('utf-8')
    assert "Date,Description,Amount,Transaction ID,Type,Account" in csv_data
    assert "2023-01-15,Test Transaction,-123.45,12345,debit,987654321" in csv_data
