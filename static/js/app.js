function toggleDropdown() {
  document.getElementById('userDropdown').classList.toggle('open');
}

document.addEventListener('click', function(e) {
  const widget = document.getElementById('userWidget');
  if (widget && !widget.contains(e.target)) {
    document.getElementById('userDropdown').classList.remove('open');
  }
});

// Zone related functions
function AddZone(id) {
    $('#zone_code').val(id);
    $('#zone_name').val('');
    $(".modal-title").text("Add Zone");
    $("#action").val("add");
    $("#actionName").text("Save");
    new bootstrap.Modal(
        document.getElementById('editZoneModal')
    ).show();
}

function editZone(id,name,status) {
    $('#zone_code').val(id);
    $('#zone_name').val(name);
    $(".modal-title").text("Edit Zone");
    $('#status option[value="' + status + '"]').prop('selected', true);
    $("#action").val("update");
    $("#actionName").text("Update");

    new bootstrap.Modal(
        document.getElementById('editZoneModal')
    ).show();
}

$('#editZoneForm').submit(function(e) {
    e.preventDefault();
    const zone_code = $('#zone_code').val();
    const zone_name = $('#zone_name').val();
    const status = $('#status').val();
    const action = $("#action").val();
    var error = false;
    var ids =['zone_code','zone_name','status'];
    for(var i=0;i<ids.length;i++){
        if(!$('#'+ids[i]).val()){
            $('#'+ids[i]+'err').show();
            error = true;
        } else {
            $('#'+ids[i]+'err').hide();
        }
    }

    if(error){
        return;
    }
    var url = action === "add" ? '/location/addzone' : '/location/updatezone';

    $.post(url, {
        zone_code: zone_code,
        zone_name: zone_name,
        status: status
    }, function(response) {
        if (response.status) {
            location.reload();
        } else if(!response.status) {
            alert(response.message);
        } else {
            alert('Error updating zone');
        }
    });
});

// District related functions
function editDistrict(id) {
    $.post('/location/getdistrict', {
        district_id: id
    }, function(data) {
        $('#district_code').val(data.DISTRICT_CODE);
        $('#district_name').val(data.NAME);
        $('#state').val(data.STATE_NAME);
        $('#zone option[value="' + data.ZONE_CODE + '"]').prop('selected', true);
        $('#status option[value="' + data.STATUS_CODE + '"]').prop('selected', true);
        $('#district_type option[value="' + data.DISTRICT_TYPE + '"]').prop('selected', true);

        new bootstrap.Modal(
            document.getElementById('editDistrictModal')
        ).show();
    });
}

$('#editDistrictForm').submit(function(e) {
    e.preventDefault();
    const district_code = $('#district_code').val();
    const district_name = $('#district_name').val();
    const state = $('#state').val();
    const zone = $('#zone').val();
    const status = $('#status').val();
    const district_type = $('#district_type').val();
    if(!district_code || !district_name || !state || !zone || !status || !district_type){
        alert('Please fill all fields');
        return;
    }
    $.post('/location/updatedistrict', {
        district_code: district_code,
        district_name: district_name,
        state: state,
        zone: zone,
        status: status,
        district_type: district_type
    }, function(response) {
        if (response.status) {
            location.reload();
        } else {
            alert('Error updating district');
        }
    });
});


// Circle related functions
function AddCircle(id) {
    $('#circle_code').val(id);
    $('#circle_name').val('');
    new bootstrap.Modal(
        document.getElementById('editCircleModal')
    ).show();
}

$('#editCircleForm').submit(function(e) {
    e.preventDefault();
    const district_code = $('#district_code').val();
    const circle_id = $('#circle_code').val();
    const circle_name = $('#circle_name').val();

    var Ids = ['district_code','circle_code','circle_name'];
    var error = false;
    for(var i=0;i<Ids.length;i++){
        if(!$('#'+Ids[i]).val()){
            $('#'+Ids[i]+'err').show();
            error = true;
        } else {
            $('#'+Ids[i]+'err').hide();
        }
    }

    if(error){
        return;
    }
    $.post('/location/addcircle', {
        district_code: district_code,
        circle_id: circle_id,
        circle_name: circle_name
    }, function(response) {
        if (response.status) {
            location.reload();
        } else {
            alert('Error updating circle');
        }
    });
});

// Location related functions
function updateStatus(id,status){
    confirmation = confirm("Are you sure you want to change the status of this location?");
    if(!confirmation){
        return;
    }
    $.post('/location/updatelocationstatus', {
        location_code: id,
        status: status
    }, function(response) {
        if (response.status) {
            location.reload();
        } else {
            alert('Error updating location status');
        }
    });
}

function editLocation(id) {
    $.post('/location/getlocation', {
        location_code: id
    }, function(data) {
        $('#location_id').val(data.LOCATION_ID);
        $('#location_type').val(data.LOCATION_TYPE);
        $('#location_type_id').val(data.LOCATION_TYPE_ID);
        $('#location_name').val(data.LOCATION_NAME);
        $('#address1').val(data.ADDRESS1);
        $('#address2').val(data.ADDRESS2);
        $('#pin').val(data.PIN_CODE);
        $('#city').val(data.CITY);
        $('#district').val(data.DISTRICT);
        $('#district_id').val(data.DISTRICT_ID);
        $('#phone').val(data.PHONE);

        new bootstrap.Modal(
            document.getElementById('editLocationModal')
        ).show();
    });
}

$('#editLocationForm').submit(function(e) {
    e.preventDefault();
    const location_id = $('#location_id').val();
    const location_type = $('#location_type_id').val();
    const location_name = $('#location_name').val();
    const address1 = $('#address1').val();
    const address2 = $('#address2').val();
    const pin = $('#pin').val();
    const city = $('#city').val();
    const district = $('#district_id').val();
    const phone = $('#phone').val();

    ids = ['location_id','location_type','location_name','address1','pin','city','district','phone'];
    var error = false;
    for(var i=0;i<ids.length;i++){
        if(!$('#'+ids[i]).val()){
            $('#'+ids[i]+'err').show();
            error = true;
        } else {
            $('#'+ids[i]+'err').hide();
        }
    }

    if(error){
        return;
    }
    $.post('/location/updatelocation', {
        location_id: location_id,
        location_type: location_type,
        location_name: location_name,
        address1: address1,
        address2: address2,
        pin: pin,
        city: city,
        district: district,
        phone: phone
    }, function(response) {
        if (response.status) {
            location.reload();
        } else {
            alert('Error updating location');
        }
    });
});
