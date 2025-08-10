define laser ranger(
	sensor(
		range [0.0 5.6]
		fov 360.0
		samples 360
	)

	color "blue"
    size [0.06 0.06 0.06]
)

define simple_robot position(
	odom_error [0.03 0.03 0.00 0.05]
	localization "odom"
	size [1.0 1.0 0.4]
	gui_nose 1
	drive "diff"
	color "red"

        # Triangle 1: Points to the right
    block(
        points 3
        point[0] [0.5 0.5]  # Center vertex
        point[1] [1.0 0.5]  # Right point
        point[2] [0.7 0.7]  # Diagonal point
        z [0.0 0.1]
    )

    # Triangle 2: Points to the top
    block(
        points 3
        point[0] [0.5 0.5]  # Center vertex
        point[1] [0.5 1.0]  # Top point
        point[2] [0.3 0.7]  # Diagonal point
        z [0.1 0.2]
    )

    # Triangle 3: Points to the left
    block(
        points 3
        point[0] [0.5 0.5]  # Center vertex
        point[1] [0.0 0.5]  # Left point
        point[2] [0.3 0.3]  # Diagonal point
        z [0.2 0.3]
    )

    # Triangle 4: Points to the bottom
    block(
        points 3
        point[0] [0.5 0.5]  # Center vertex
        point[1] [0.5 0.0]  # Bottom point
        point[2] [0.7 0.3]  # Diagonal point
        z [0.3 0.4]
    )

	laser(pose [0.23 0.0 -0.15 0.0])
)