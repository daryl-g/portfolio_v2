<script lang="ts">
	// Custom components
	import Nav from '$lib/components/nav/Nav.svelte';
</script>

<header class="header-content">
	<a href="/" class="title-link">
		<div class="title">
			<p>Daryl Dao</p>
		</div>
	</a>

	<Nav />
</header>

<style>
	.header-content {
		display: flex;
		position: relative;
		top: 1.5rem;
		margin-inline: auto;
		z-index: 1;
	}

	.title {
		text-decoration: none;
		font-family: 'Source Serif 4', sans-serif;
		font-weight: 500;
		font-size: 1.5rem;
		color: #e0af68;
	}

	/* Responsive layout */
	@media (min-width: 768px) {
		.header-content {
			width: 60vw;
		}
	}

	@media (max-width: 767px) {
		.header-content {
			width: 90vw;
		}
	}
</style>
