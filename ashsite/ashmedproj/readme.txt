eb init -p python-3.9 -r us-east-1 ashmed-app
// EB will automatically set the RDS_* environment variables for you.
eb create --database --database.engine postgres --database.instance db.t3.micro ashmed-prod-env