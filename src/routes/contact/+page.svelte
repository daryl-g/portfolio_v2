<script lang="ts">
	// Custom components
	import Discord from '#lib/components/contact/Discord.svelte';
	import Mail from '#lib/components/contact/Mail.svelte';
	import Bluesky from '#lib/components/contact/Bluesky.svelte';
</script>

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
