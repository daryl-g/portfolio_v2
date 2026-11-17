<script lang="ts">
	// Custom components
	import Discord from '#lib/components/contact/Discord.svelte';
	import Mail from '#lib/components/contact/Mail.svelte';
	import Bluesky from '#lib/components/contact/Bluesky.svelte';
</script>

<div class="contact-content">
	<div class="contact-grid">
		<Discord />
		<Mail />
		<Bluesky />
	</div>
</div>

<style>
	.contact-content {
		display: flex;
		flex-direction: column;
	}

	.contact-grid {
		flex: 1;
		gap: 1rem;
		align-content: center;
		margin-inline: auto;
		border-radius: 20px;
	}

	/* Responsive layout */
	@media (min-width: 1080px) {
		.contact-content {
			width: 80dvw;
			margin-inline: auto;
		}
		.contact-grid {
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
		.contact-grid {
			display: flex;
			flex-direction: column;
			width: 90%;
			margin-top: 3rem;
		}
	}
</style>
