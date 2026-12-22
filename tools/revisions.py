PINNED_RELEASES = {
	'15.9': ('15.9.128.73', 'ac27cdef9f6b34eb0df0842974001cc4fcca4dbc'),
}


def getPinnedRelease(version):
	branch = '.'.join(version.split('.')[:2])
	pin = PINNED_RELEASES.get(branch)
	if pin is not None and version not in (branch, pin[0]):
		raise RuntimeError(f'V8 {branch} is pinned to {pin[0]}, but {version} was requested.')
	return pin
