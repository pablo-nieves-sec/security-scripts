# Import / Initialize Variables
$Devicelist =
import

-csv
"C:\Users\tvmadmin\Desktop\update_intune_group.csv"
# $csvFilePath = "C:\Users\tvmadmin\Desktop\intune_device_list_ring1.csv"

# Iterates through Device list and adds the ID into the ObjectIDArray
foreach($device in $DeviceList){

# write-host $device.DeviceName
# Define the search device name (replace with the actual search term)
$searchDevice = $device.DeviceName

# Get the device Id using the display name
$deviceId = (Get - MgBetaDevice - Search "displayName:$searchDevice" -ConsistencyLevel eventual -Top 1).Id
# Write-Host $deviceId

# Retrieve the device details using the device Id
# $deviceDetails = Get-MgBetaDevice -DeviceId $deviceId
$registeredOwners = Get - MgBetaDeviceRegisteredOwner - DeviceId $deviceId

# write-host $searchDevice,$registeredOwners.AdditionalProperties.userPrincipalName

# $complianceState = Get-MgBetaUserManagedDeviceCompliancePolicyState -ManagedDeviceId $deviceId -UserID $registeredOwners
$complianceState = (Get - MgDevice - DeviceId $deviceId).IsCompliant


$deviceInfo = [PSCustomObject] @ {
    DeviceID = $deviceId
DeviceName = $searchDevice
UserName = $registeredOwners.AdditionalProperties.userPrincipalName
ComplianceState = $complianceState
}

$deviceInfo  # | Export-Csv -Path $csvFilePath -NoTypeInformation -Append


}

