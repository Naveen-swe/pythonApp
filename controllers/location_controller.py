import psycopg2
from flask import Blueprint, render_template, request, redirect, url_for, session, flash

from services.auth_service import login_required
from services.location_service import *
from config import PER_PAGE

location_bp = Blueprint("location", __name__, url_prefix="/location")

# Zone Management starts here
@location_bp.route("/zones")
@login_required
def zones():
    page   = max(1, request.args.get("page", 1, type=int))
    search = request.args.get("q", "").strip()

    try:
        zones_list, total = get_zones_page(page, search)
    except psycopg2.OperationalError:
        flash("Could not fetch zones.", "danger")
        zones_list, total = [], 0

    total_pages = max(1, (total + PER_PAGE - 1) // PER_PAGE)
    return render_template(
        "location/zones.html",
        zones_list=zones_list,
        page=page,
        total_pages=total_pages,
        total=total,
        maxZoneId=total,
        search=search,
        active_tab="zones",
    )

# Add Zone Details
@location_bp.route("/addzone",methods=["POST"])
@login_required
def add_zone():
    zone_code = request.form.get("zone_code")
    zone_name = request.form.get("zone_name")
    status = request.form.get("status")
    getZones = get_zones()
    if any(zone["ZONE_CODE"] == zone_code for zone in getZones):
        return {"status": False, "message": "Zone code already exists."}
    # Logic to add the zone in the database
    result = add_zone_in_db(zone_code, zone_name, status)

    return {"status": result}

# Update Zone Details
@location_bp.route("/updatezone",methods=["POST"])
@login_required
def update_zone():
    zone_code = request.form.get("zone_code")
    zone_name = request.form.get("zone_name")
    status = request.form.get("status")

    # Logic to update the zone in the database
    result = update_zone_in_db(zone_code, zone_name, status)

    return {"status": result}


#District Management starts here
@location_bp.route("/districts")
@login_required
def districts():
    page   = max(1, request.args.get("page", 1, type=int))
    search = request.args.get("q", "").strip()

    try:
        districts_list, total = get_districts_page(page, search)
        zones = get_zones()
    except psycopg2.OperationalError:
        flash("Could not fetch districts.", "danger")
        districts_list, total, zones = [], 0, []

    total_pages = max(1, (total + PER_PAGE - 1) // PER_PAGE)
    return render_template(
        "location/districts.html",
        districts_list=districts_list,
        page=page,
        total_pages=total_pages,
        total=total,
        search=search,
        active_tab="districts",
        zones=zones,
    )

# Fetch District Details
@location_bp.route("/getdistrict",methods=["POST"])
@login_required
def get_district():
    district_id = request.form.get("district_id")
    district = get_district_byid(district_id)
    result = {
        "ID": district_id,
        "NAME": district["NAME"],
        "DISTRICT_CODE": district["DISTRICT_CODE"],
        "ZONE_CODE": district["ZONE_ID"],
        "STATUS_CODE": district["STATUS"],
        "DISTRICT_TYPE": district["DISTRICT_TYPE"],
        "STATE_NAME": district["STATE"],
        "zones": get_zones()
    }
    return result

# Add District Details
@location_bp.route("/updatedistrict",methods=["POST"])
@login_required
def update_district():
    district_code = request.form.get("district_code")
    district_name = request.form.get("district_name")
    state = request.form.get("state")
    zone = request.form.get("zone")
    status = request.form.get("status")
    district_type = request.form.get("district_type")

    # Logic to update the district in the database
    result = update_district_in_db(district_code, district_name, zone, district_type, status)

    return {"status": result}


#Circle Management starts here
@location_bp.route("/circles")
@login_required
def circles():
    page   = max(1, request.args.get("page", 1, type=int))
    search = request.args.get("q", "").strip()

    try:
        circles_list, districts, total = get_circles_page(page, search)
    except psycopg2.OperationalError:
        flash("Could not fetch circles.", "danger")
        circles_list, districts, total = [], [], 0

    total_pages = max(1, (total + PER_PAGE - 1) // PER_PAGE)
    return render_template(
        "location/circles.html",
        circles_list=circles_list,
        districts=districts,
        page=page,
        total_pages=total_pages,
        total=total,
        MaxCircleId=total,
        search=search,
        active_tab="circles",
    )

@location_bp.route("/addcircle",methods=["POST"])
@login_required
def add_circle():
    district_code = request.form.get("district_code")
    circle_id = request.form.get("circle_id")
    circle_name = request.form.get("circle_name")

    # Logic to add the circle in the database
    result = add_circle_in_db(district_code, circle_id, circle_name)

    return {"status": result}


# Locations Management starts here
@location_bp.route("/index")
@login_required
def index():
    page   = max(1, request.args.get("page", 1, type=int))
    search = request.args.get("q", "").strip()

    try:
        location_list, total = get_locations_page(page, search)
    except psycopg2.OperationalError:
        flash("Could not fetch locations.", "danger")
        location_list, total = [], 0

    total_pages = max(1, (total + PER_PAGE - 1) // PER_PAGE)
    return render_template(
        "location/index.html",
        location_list=location_list,
        page=page,
        total_pages=total_pages,
        total=total,
        MaxCircleId=total,
        search=search,
        active_tab="locations",
    )

# Update Location By Location Id
@location_bp.route("/updatelocationstatus",methods=["POST"])
@login_required
def update_location_status():
    location_code = request.form.get("location_code")
    status = request.form.get("status")
    new_status = "A" if status == "IA" else "IA"

    # Logic to update the location status in the database
    result = update_location_status_in_db(location_code, new_status)

    return {"status": result}

@location_bp.route("/getlocation", methods=["POST"])
@login_required
def getlocation():
    location_code = request.form.get("location_code")

    result = get_location_by_code(location_code)

    return {
        "LOCATION_ID": result['ID'],
        "LOCATION_TYPE": result['LOCATION_TYPE_NAME'],
        "LOCATION_TYPE_ID": result['LOCATION_TYPE_ID'],
        "LOCATION_NAME": result['NAME'],
        "ADDRESS1": result['ADDRESS1'],
        "ADDRESS2": result['ADDRESS2'],
        "PIN_CODE": result['PIN_CODE'],
        "CITY": result['CITY'],
        "DISTRICT": result['DISTRICT_NAME'],
        "DISTRICT_ID": result['DISTRICT_ID'],
        "PHONE": result['PHONE_NUMBER'],
    }


@location_bp.route("/updatelocation", methods=["POST"])
@login_required
def update_location():
    
    result = update_location_in_db(request.form.to_dict())

    return {"status": result}


#Location Type Management starts here
@location_bp.route("/locationtypes")
@login_required
def locationtypes():
    page   = max(1, request.args.get("page", 1, type=int))
    search = request.args.get("q", "").strip()

    try:
        locationtype_list, total = get_locationtypes_page(page, search)
    except psycopg2.OperationalError:
        flash("Could not fetch location types.", "danger")
        locationtype_list, total = [], 0
    print(locationtype_list)
    total_pages = max(1, (total + PER_PAGE - 1) // PER_PAGE)
    return render_template(
        "location/locationtype.html",
        locationtype_list=locationtype_list,
        page=page,
        total_pages=total_pages,
        total=total,
        MaxCircleId=total,
        search=search,
        active_tab="locationtypes",
    )