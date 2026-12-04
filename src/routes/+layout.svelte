<script lang="ts">
	// Default imports
	import './layout.css';
	import favicon from '#lib/assets/favicon.jpg';

	// Custom component imports
	import Header from '#lib/components/Header.svelte';
	import Footer from '#lib/components/Footer.svelte';

	// Transitions
	import { fly } from 'svelte/transition';
	import { page } from '$app/state';

	let { children } = $props();
</script>

<svelte:head>
	<link rel="icon" href={favicon} />
	<title>Daryl Dao | Portfolio</title>
	<meta
		name="description"
		content="Hi! I'm Daryl, a versatile and dynamic football analyst, data scientist, and software developer."
	/>
	<link rel="canonical" href="https://daryldao.com" />

	<meta property="og:type" content="website" />
	<meta property="og:title" content="Daryl Dao | Portfolio" />
	<meta
		property="og:description"
		content="Hi! I'm Daryl, a versatile and dynamic football analyst, data scientist, and software developer."
	/>
	<meta property="og:url" content="https://daryldao.com" />
</svelte:head>

<main class="hey-its-me">
	<Header />

	{#key page.url.pathname || page.url.href}
		<div
			class="fancy-moving-thingy-protector"
			in:fly={{ x: 32, duration: 300 }}
			out:fly={{ x: -32, duration: 180 }}
		>
			{@render children()}
		</div>
	{/key}

	<Footer />
</main>

<style>
	/* Global layout styling */
	:global(html, body) {
		height: 100dvh;
		background: linear-gradient(45deg, #0a0022 30%, #1a163a 100%);
		font-family: 'Noto Sans', 'Open Sans', system-ui, sans-serif;
	}

	.hey-its-me {
		max-height: 100dvh;
		display: flex;
		flex-direction: column;
		position: relative;
		overflow-y: auto;
		margin-inline: auto;
		scrollbar-width: none;
		-ms-overflow-style: none;
	}

	/* Hide scrollbar */
	.hey-its-me::-webkit-scrollbar {
		width: 0px;
		background: transparent;
	}

	@media (max-width: 480px) {
		.fancy-moving-thingy-protector {
			height: fit-content;
		}
	}
</style>
