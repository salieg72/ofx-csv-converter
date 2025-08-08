from flask import Flask, render_template, request, send_file, flash, redirect, url_for
import ofxparse
import csv
import io
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert_file():
    if 'ofx_file' not in request.files:
        flash('No file selected')
        return redirect(request.url)
    
    file = request.files['ofx_file']
    
    if file.filename == '':
        flash('No file selected')
        return redirect(request.url)
    
    if file and file.filename.endswith('.ofx'):
        try:
            # Parse OFX file
            ofx = ofxparse.OfxParser.parse(file.stream)
            
            # Create CSV in memory
            output = io.StringIO()
            writer = csv.writer(output)
            
            # Write CSV header
            writer.writerow([
                'Date', 'Description', 'Amount', 'Transaction ID', 'Type', 'Account'
            ])
            
            # Process transactions
            for account in ofx.accounts:
                account_id = account.account_id or 'N/A'
                for transaction in account.statement.transactions:
                    writer.writerow([
                        transaction.date.strftime('%Y-%m-%d') if transaction.date else '',
                        transaction.payee or transaction.memo or '',
                        transaction.amount,
                        transaction.id,
                        transaction.type,
                        account_id
                    ])
            
            # Create response
            output.seek(0)
            csv_filename = f"converted_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            
            return send_file(
                io.BytesIO(output.getvalue().encode()),
                mimetype='text/csv',
                as_attachment=True,
                download_name=csv_filename
            )
            
        except Exception as e:
            flash(f'Error processing file: {str(e)}')
            return redirect(request.url)
    else:
        flash('Please upload a valid OFX file')
        return redirect(request.url)

if __name__ == '__main__':
    app.run(debug=True)
