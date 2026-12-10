<script lang="ts">
	// Default imports
	import './layout.css';

	// Custom component imports
	import Header from '#lib/components/Header.svelte';
	import Footer from '#lib/components/Footer.svelte';

	// Transitions
	import { fly } from 'svelte/transition';
	import { page } from '$app/state';

	let { children } = $props();

	export const prerender = true;
</script>

<svelte:head>
	<link
		rel="icon"
		href="https://daryldao.com/wp-content/uploads/2024/12/cropped-dallc2b7e-2024-12-23-15.46.41-a-minimalist-site-icon-featuring-the-letter-d-in-a-cyberpunk-tokyo-night-theme.-the-letter-d-is-a-simple-bold-sans-serif-font-illuminated-in-neo.webp"
	/>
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

	<meta
		property="og:image"
		content="https://dgouilard5.wordpress.com/wp-content/uploads/2026/12/social-preview.png"
	/>
	<meta property="og:image:width" content="1920" />
	<meta property="og:image:height" content="1080" />
	<meta name="twitter:card" content="summary_large_image" />
	<meta
		name="twitter:image"
		content="https://dgouilard5.wordpress.com/wp-content/uploads/2026/12/social-preview.png"
	/>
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

	/* Styling for individual Showcase page */
	:global(.many-things-i-worked-on h2) {
		width: fit-content;
		padding: 0.4rem 1rem;
		border-radius: 20px;
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 600;
		font-size: 1.3rem;
		text-align: center;
	}

	:global(.many-things-i-worked-on h3) {
		color: #fff;
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 500;
		font-size: 1.2rem;
	}

	:global(.many-things-i-worked-on p),
	:global(.many-things-i-worked-on a) {
		color: #fff;
		font-family: 'Inter', system-ui, sans-serif;
		font-weight: 400;
		font-size: 1.05rem;
	}

	:global(.collaborators),
	:global(.background),
	:global(.research),
	:global(.effects) {
		display: flex;
		flex-direction: column;
		gap: 0.5rem;
	}

	:global(.collaborators-header) {
		background-color: #9ece6a;
	}

	:global(.background-header) {
		background-color: #ff9e64;
	}

	:global(.research-header) {
		background-color: #bb9af7;
	}

	:global(.effects-header) {
		background-color: #73daca;
	}

	/* Section styling */
	:global(.project-thingies) {
		display: flex;
		flex-direction: column;
		gap: 1.2rem;
		margin: 0.8rem 0.2rem;
	}

	:global(.project-thingies img) {
		height: 100%;
	}

	:global(.project-artifacts) {
		display: flex;
		flex-direction: row;
		gap: 0.7rem;
		overflow: scroll;
	}

	:global(.collaborators-list),
	:global(.constraints-list) {
		display: flex;
		flex-direction: column;
		gap: 0.5rem;
	}

	:global(.project-contents) {
		display: flex;
		flex-direction: column;
		gap: 0.7rem;
	}

	:global(.project-effects) {
		display: flex;
		flex-direction: column;
		gap: 0.5rem;
		overflow-y: scroll;
	}

	:global(.project-effects img) {
		border-radius: 20px;
	}

	@media (min-width: 1024px) {
		:global(.project-thingies) {
			flex-direction: row;
		}

		:global(.project-thingies img) {
			height: auto;
		}

		:global(.project-artifacts) {
			width: 35%;
			flex-direction: column;
		}

		:global(.project-contents) {
			width: 65%;
		}

		:global(.project-effects) {
			flex-direction: row;
		}
	}
</style>
