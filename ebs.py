import boto3

def get_ebs_volume_report():
    """
    Retrieves information about EBS volumes in the current AWS region
    and returns it as a list of dictionaries.
    """
    ec2_client = boto3.client('ec2')
    volumes_data = []

    try:
        response = ec2_client.describe_volumes()
        for volume in response['Volumes']:
            volume_info = {
                'VolumeId': volume['VolumeId'],
                'State': volume['State'],
                'SizeGB': volume['Size'],
                'VolumeType': volume['VolumeType'],
                'AvailabilityZone': volume['AvailabilityZone'],
                'Encrypted': volume['Encrypted'],
                'CreationTime': volume['CreateTime'].isoformat(),
                'Tags': {tag['Key']: tag['Value'] for tag in volume.get('Tags', [])}
            }
            # Add attached instance information if available
            if volume.get('Attachments'):
                volume_info['AttachedInstanceId'] = volume['Attachments'][0]['InstanceId']
            else:
                volume_info['AttachedInstanceId'] = 'N/A'
            volumes_data.append(volume_info)
    except Exception as e:
        print(f"Error retrieving EBS volumes: {e}")
    return volumes_data

if __name__ == "__main__":
    ebs_volumes = get_ebs_volume_report()

    if ebs_volumes:
        print("EBS Volume Report:")
        for volume in ebs_volumes:
            print(f"  Volume ID: {volume['VolumeId']}")
            print(f"  State: {volume['State']}")
            print(f"  Size (GB): {volume['SizeGB']}")
            print(f"  Type: {volume['VolumeType']}")
            print(f"  Availability Zone: {volume['AvailabilityZone']}")
            print(f"  Encrypted: {volume['Encrypted']}")
            print(f"  Creation Time: {volume['CreationTime']}")
            print(f"  Attached Instance: {volume['AttachedInstanceId']}")
            if volume['Tags']:
                print(f"  Tags: {volume['Tags']}")
            print("-" * 30)
    else:
        print("No EBS volumes found or an error occurred.")
