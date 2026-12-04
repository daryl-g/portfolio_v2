<script lang="ts">
	const mutedDivider: {
		startColor: string;
		middleColor: string;
		endColor: string;
	} = {
		startColor: '#c0c0c01a',
		middleColor: '#c0c0c01a',
		endColor: '#c0c0c01a'
	};

	// Custom components
	import Expander from '#lib/components/Expander.svelte';
	import Divider from '#lib/components/Divider.svelte';
</script>

<Expander header={'QUT Centre for Data Science'} bgColour={'#264394'} headerColour={'#fff'}>
	<div class="qut-contents many-things-i-worked-on">
		<section class="collaborators">
			<h2 class="collaborators-header">Collaborators</h2>
			<a
				href="https://www.linkedin.com/in/kerrie-mengersen-197347208/"
				target="_blank"
				rel="noopener"
				referrerpolicy="no-referrer-when-downgrade"
			>
				Associate Professor Kerrie Mengersen, Project Supervisor & QUT's Director of Centre for Data
				Science
			</a>
		</section>
		<section class="background">
			<Divider {...mutedDivider} thickness={'2px'} />
			<h2 class="background-header">Background</h2>
			<p>
				For the 2023 summer break, I undertook a short research project with QUT's Centre for Data
				Science focusing on using machine learning models and player performance data to predict
				injuries for Australian Football League (AFL) players. The challenge proposed to me by
				Associate Professor Kerrie Mengersen was to find and train machine learning models to
				increase the effectiveness and possibility of finding injuries based on player's workload
				and develop training schedules to properly monitor their injury risk.
			</p>
		</section>
		<section class="research">
			<Divider {...mutedDivider} thickness={'2px'} />
			<div class="project-artifacts">
				<img
					src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/image_2024-12-25_154924607.png"
					alt="The poster of my research project about using machine learning to predict injuries for the AFL for the 2024 QUT Vacation Research program"
				/>
				<img
					src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/12/injuredtree.png"
					alt="Decision tree predicting an athlete's injury susceptibility"
				/>
				<img
					src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/12/severitytree.png"
					alt="Decision tree predicting an athlete's injury severity"
				/>
			</div>
			<Divider {...mutedDivider} thickness={'2px'} />
			<h2 class="research-header">Research</h2>
			<p>
				Due to the short timeframe of the project, which also took place during the summer break, it
				was agreed that the focus of the project was identifying key metrics to predicting injuries
				and building the most effective prediction model as possible after taking into account the
				constraints of the project. I was also encouraged to do more research and read more research
				papers to understand how AFL players treat injuries and the difference between
				football/soccer and AFL in monitoring player workload to prevent injuries.
			</p>
			<p>
				The project was done entirely using R and open-source AFL data published by other
				maintainers. From the open-source data collected for the project, many irrelevant and
				unrelated metrics were filtered out using the Principal Component Analysis (PCA) technique.
				This was done to determine how influential each collected metric was to the final
				predictions made by the machine learning model, in which a specific threshold was
				established to retain the key, influential metrics that the model was then trained on.
			</p>
			<p>
				Many research papers that I read attempted to fit a decision tree model, which also became
				the chosen model and focus of the project. Combining the key metrics identified using PCA
				and a different predictive model to assign an importance value for each metric, a decision
				tree model was fitted and built upon the knowledge gathered from other research and the work
				done on identifying relevant metrics.
			</p>
		</section>
		<section class="effects">
			<Divider {...mutedDivider} thickness={'2px'} />
			<h2 class="effects-header">Results</h2>
			<p>
				The research found similar findings to other research related to injuries in sports: if a
				player accelerates, decelerates, or changes speed more often during a long and extended
				training or game session, the likelihood of sustaining a high severity injury increases
				significantly. This leads to a lot of pressure being applied onto the athlete’s lower limb,
				especially on the knees.
			</p>
			<p>
				The research also found many thresholds influencing a player's injury susceptibility and
				severity, including number of sprints, accelerations, decelerations, speed changes
				attempted, distance covered during the match. All of these factors aligned with
				preconceptions and past research in sports science from different team sports, which proved
				to be useful for fitness coaches and sport scientists in monitoring player workload and
				developing effective training exercises and sessions.
			</p>
		</section>
	</div>
</Expander>

<style>
	.qut-contents {
		width: 100%;
		display: flex;
		flex-direction: column;
		gap: 0.5rem;
	}

	.project-artifacts {
		width: 100%;
		display: flex;
		flex-direction: row;
	}

	.qut-contents img {
		width: auto;
		height: 25rem;
		border-radius: 20px;
		object-fit: contain;
	}
</style>
