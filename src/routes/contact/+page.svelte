<script lang="ts">
	// Custom components
	import Discord from '#lib/components/contact/Discord.svelte';
	import Mail from '#lib/components/contact/Mail.svelte';
	import Bluesky from '#lib/components/contact/Bluesky.svelte';
</script>

<svelte:head>
	<link
		rel="icon"
		href="https://daryldao.com/wp-content/uploads/2024/12/cropped-dallc2b7e-2024-12-23-15.46.41-a-minimalist-site-icon-featuring-the-letter-d-in-a-cyberpunk-tokyo-night-theme.-the-letter-d-is-a-simple-bold-sans-serif-font-illuminated-in-neo.webp"
	/>
	<title>Contact | Daryl Dao | Portfolio</title>
	<meta
		name="description"
		content="Reach out to Daryl if you want to chat anything football-related or just want to catch up!"
	/>
	<link rel="canonical" href="https://daryldao.com/contact" />

	<meta property="og:type" content="website" />
	<meta property="og:title" content="Contact | Daryl Dao | Portfolio" />
	<meta
		property="og:description"
		content="Reach out to Daryl if you want to chat anything football-related or just want to catch up!"
	/>
	<meta property="og:url" content="https://daryldao.com/showcase/contact" />
</svelte:head>

<div class="a-text-message-will-do">
	<div class="supposed-to-be-a-desktop">
		<Discord />
		<Mail />
		<Bluesky />
	</div>
</div>

<style>
	.a-text-message-will-do {
		display: flex;
		flex-direction: column;
	}

	.supposed-to-be-a-desktop {
		flex: 1;
		gap: 1rem;
		align-content: center;
		margin-inline: auto;
		border-radius: 20px;
	}

	/* Responsive layout */
	@media (min-width: 1080px) {
		.a-text-message-will-do {
			width: 80dvw;
			margin-inline: auto;
		}
		.supposed-to-be-a-desktop {
			display: grid;
			grid-template:
				'discord discord' auto
				'mail bluesky' auto
				/ minmax(0, 1fr) minmax(0, 1fr);
			width: 50dvw;
			min-height: 95dvh;
		}
	}
	@media (max-width: 1079px) {
		.supposed-to-be-a-desktop {
			display: flex;
			flex-direction: column;
			width: 90%;
			margin-top: 3rem;
		}
	}
</style>
