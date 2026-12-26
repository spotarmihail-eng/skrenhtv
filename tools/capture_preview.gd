extends SceneTree

func _initialize() -> void:
	call_deferred("_capture_scene")

func _capture_scene() -> void:
	var packed_scene := load("res://scenes/main.tscn") as PackedScene
	if packed_scene == null:
		push_error("Cannot load res://scenes/main.tscn")
		quit(2)
		return

	var scene_instance := packed_scene.instantiate()
	root.add_child(scene_instance)

	await process_frame
	await process_frame
	await create_timer(10.0).timeout
	await process_frame

	var viewport_image: Image = root.get_texture().get_image()
	if viewport_image == null or viewport_image.is_empty():
		push_error("Main viewport returned an empty image")
		quit(3)
		return

	var workspace := OS.get_environment("GITHUB_WORKSPACE")
	if workspace.is_empty():
		workspace = "."

	var output_path := workspace.path_join("dist").path_join("DarkStream_preview.png")
	var save_error := viewport_image.save_png(output_path)
	if save_error != OK:
		push_error("Cannot save preview PNG. Error: %s" % save_error)
		quit(4)
		return

	print("Saved actual Godot viewport screenshot: %s (%dx%d)" % [
		output_path,
		viewport_image.get_width(),
		viewport_image.get_height()
	])
	quit(0)
